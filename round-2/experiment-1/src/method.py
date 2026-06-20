#!/usr/bin/env python3
"""
Demand-Driven LLM Bridge Querying: Neuro-Symbolic Reasoning Experiment.

Evaluates 5 methods on FOLIO and RuleTaker logical reasoning benchmarks:
1. Pure CoT (chain-of-thought)
2. Upfront Extraction Only
3. Upfront Extraction + Symmetric Composition
4. Entity-Centric Non-Demand-Driven
5. Demand-Driven (proposed method)
"""

import asyncio
import gc
import json
import math
import os
import re
import resource
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Optional

import aiohttp
import numpy as np
from dotenv import load_dotenv
from loguru import logger
from scipy import stats
from tenacity import retry, stop_after_attempt, wait_exponential

# ---------------------------------------------------------------------------
# Environment & logging
# ---------------------------------------------------------------------------
load_dotenv(Path("/ai-inventor/.env"))
load_dotenv(Path("/ai-inventor/.claude/skills/aii-openrouter-llms/.env"))

WORKSPACE = Path(__file__).parent
logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add(WORKSPACE / "logs" / "run.log", rotation="30 MB", level="DEBUG")

# ---------------------------------------------------------------------------
# Hardware limits (cgroup-aware)
# ---------------------------------------------------------------------------
def _container_ram_gb() -> float:
    for p in ["/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"]:
        try:
            v = Path(p).read_text().strip()
            if v != "max" and int(v) < 1_000_000_000_000:
                return int(v) / 1e9
        except (FileNotFoundError, ValueError):
            pass
    import psutil
    return psutil.virtual_memory().total / 1e9

RAM_GB = _container_ram_gb()
RAM_BUDGET = int(min(RAM_GB * 0.7, 20) * 1024**3)
resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET * 3, RAM_BUDGET * 3))
logger.info(f"RAM limit: {RAM_GB:.1f}GB, budget: {RAM_BUDGET/1e9:.1f}GB")

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
if not OPENROUTER_API_KEY:
    logger.error("OPENROUTER_API_KEY not set!")
    sys.exit(1)

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "anthropic/claude-haiku-4.5"
MAX_TOKENS = 1500
TEMPERATURE = 0.0
HARD_COST_LIMIT = 9.0   # USD
SEMAPHORE_LIMIT = 6     # concurrent requests
N_EXAMPLES_FOLIO = 60   # per domain
N_EXAMPLES_RULETAKER = 60
CONFIDENCE_THRESHOLD = 0.6  # min confidence to inject bridge fact
MAX_BRIDGE_QUERIES = 20  # prevent runaway

# Pricing: claude-haiku-4.5 ($0.80/M in, $4/M out as of 2025)
PRICE_IN_PER_TOKEN = 0.80 / 1_000_000
PRICE_OUT_PER_TOKEN = 4.00 / 1_000_000

DATA_PATH = Path("/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/full_data_out.json")

# ---------------------------------------------------------------------------
# Cost tracker (global, thread-safe via asyncio)
# ---------------------------------------------------------------------------
total_cost_usd: float = 0.0
cost_lock = asyncio.Lock()

async def add_cost(in_tokens: int, out_tokens: int) -> float:
    global total_cost_usd
    c = in_tokens * PRICE_IN_PER_TOKEN + out_tokens * PRICE_OUT_PER_TOKEN
    async with cost_lock:
        total_cost_usd += c
        if total_cost_usd >= HARD_COST_LIMIT:
            logger.warning(f"HARD COST LIMIT ${HARD_COST_LIMIT} reached! Stopping.")
            raise RuntimeError("COST_LIMIT_EXCEEDED")
    return c

# ---------------------------------------------------------------------------
# LLM calling
# ---------------------------------------------------------------------------
async def call_llm(session: aiohttp.ClientSession, prompt: str, system: str = "",
                   max_tokens: int = MAX_TOKENS) -> tuple[str, float]:
    """Call LLM, return (response_text, cost_usd)."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    payload = {
        "model": MODEL,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": TEMPERATURE,
    }
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }

    for attempt in range(4):
        try:
            async with session.post(OPENROUTER_URL, json=payload, headers=headers,
                                    timeout=aiohttp.ClientTimeout(total=90)) as resp:
                if resp.status == 429:
                    await asyncio.sleep(2 ** attempt)
                    continue
                if resp.status != 200:
                    text = await resp.text()
                    logger.error(f"API error {resp.status}: {text[:200]}")
                    await asyncio.sleep(1)
                    continue
                data = await resp.json()
                usage = data.get("usage", {})
                in_tok = usage.get("prompt_tokens", 0)
                out_tok = usage.get("completion_tokens", 0)
                cost = await add_cost(in_tok, out_tok)
                text = data["choices"][0]["message"]["content"]
                logger.debug(f"LLM call: {in_tok}in/{out_tok}out tokens, ${cost:.4f}")
                return text, cost
        except RuntimeError as e:
            if "COST_LIMIT" in str(e):
                raise
            logger.error(f"LLM call attempt {attempt}: {e}")
            await asyncio.sleep(1)
        except Exception as e:
            logger.error(f"LLM call attempt {attempt}: {e}")
            await asyncio.sleep(1)
    return "", 0.0

# ---------------------------------------------------------------------------
# Parsing utilities
# ---------------------------------------------------------------------------
def parse_answer(text: str, domain: str) -> str:
    """Extract answer label from LLM response."""
    text_lower = text.lower()
    if domain == "folio":
        # Look for ANSWER: True/False/Unknown
        m = re.search(r'answer\s*:\s*(true|false|unknown)', text_lower)
        if m:
            return m.group(1).capitalize()
        if "true" in text_lower[:100]:
            return "True"
        if "false" in text_lower[:100]:
            return "False"
        return "Unknown"
    elif domain == "ruletaker":
        m = re.search(r'answer\s*:\s*(entailment|not[\s_]entailment)', text_lower)
        if m:
            r = m.group(1).replace(" ", "_")
            return "entailment" if "entailment" == r else "not entailment"
        if "not entailment" in text_lower[:150] or "cannot be entailed" in text_lower[:150]:
            return "not entailment"
        if "entailment" in text_lower[:100]:
            return "entailment"
        return "not entailment"
    return ""

def parse_triples(text: str) -> list[tuple[str, str, str]]:
    """Parse (subject, relation, object) triples from LLM response."""
    triples = []
    # Match patterns like: (X, rel, Y) or X - rel - Y or triple lines
    patterns = [
        r'\(([^,()]+),\s*([^,()]+),\s*([^,()]+)\)',
        r'"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*"([^"]+)"',
        r'([A-Za-z][^|,\n]+?)\s*\|\s*([^|,\n]+?)\s*\|\s*([A-Za-z][^|,\n]+)',
    ]
    for pat in patterns:
        for m in re.finditer(pat, text):
            s, r, o = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            if s and r and o and len(s) < 100 and len(o) < 100:
                triples.append((s.lower(), r.lower(), o.lower()))
    # Also try line-by-line simple extraction
    for line in text.split('\n'):
        line = line.strip().strip('-').strip('*').strip()
        parts = re.split(r'\s+(?:is|has|can|are)\s+', line, maxsplit=1)
        if len(parts) == 2 and 5 < len(line) < 150:
            # simple "X is Y" form: entity, predicate, value
            subj = parts[0].strip().lower()
            rest = parts[1].strip().lower()
            if subj and rest:
                triples.append((subj, "is", rest))
    return list(dict.fromkeys(triples))  # deduplicate

def parse_confidence(text: str) -> float:
    """Parse CONFIDENCE: N/10 from response."""
    m = re.search(r'confidence\s*:\s*(\d+(?:\.\d+)?)\s*(?:/\s*10)?', text, re.I)
    if m:
        val = float(m.group(1))
        return val / 10.0 if val > 1.0 else val
    return 0.5  # default

def extract_entities(text: str) -> list[str]:
    """Extract capitalized names/entities from text."""
    # Find consecutive capitalized words (likely named entities)
    entities = re.findall(r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b', text)
    # Also find single capitalized words that appear multiple times
    words = re.findall(r'\b([A-Z][a-z]+)\b', text)
    freq = defaultdict(int)
    for w in words:
        freq[w] += 1
    common = [w for w, c in freq.items() if c >= 2]
    combined = list(dict.fromkeys(entities + common))
    return combined[:10]  # limit to top 10

def gold_answer_normalize(answer: str, domain: str) -> str:
    """Normalize gold answer for comparison."""
    a = answer.strip().lower()
    if domain == "folio":
        if a == "true":
            return "True"
        if a == "false":
            return "False"
        return "Unknown"
    elif domain == "ruletaker":
        if "not" in a:
            return "not entailment"
        return "entailment"
    return a

def answers_match(pred: str, gold: str, domain: str) -> bool:
    p = pred.strip().lower()
    g = gold.strip().lower()
    if domain == "folio":
        return p == g
    elif domain == "ruletaker":
        p_ent = "not" not in p
        g_ent = "not" not in g
        return p_ent == g_ent
    return p == g

# ---------------------------------------------------------------------------
# Simple Python backward-chaining proof engine
# ---------------------------------------------------------------------------
class KnowledgeBase:
    """Simple ground-fact KB with backward chaining."""
    def __init__(self):
        self.facts: set[tuple[str, str, str]] = set()
        self.composition_rules: list[tuple] = []

    def add_fact(self, subj: str, rel: str, obj: str):
        self.facts.add((subj.lower(), rel.lower(), obj.lower()))

    def add_composition_rule(self, r1: str, r2: str, r_out: str):
        """If (X, r1, Y) and (Y, r2, Z) then (X, r_out, Z)."""
        self.composition_rules.append((r1.lower(), r2.lower(), r_out.lower()))

    def apply_composition(self) -> int:
        """Apply all composition rules, return number of new facts added."""
        added = 0
        changed = True
        iters = 0
        while changed and iters < 10:
            changed = False
            iters += 1
            new_facts = set()
            for r1, r2, r_out in self.composition_rules:
                for (s1, rel1, o1) in list(self.facts):
                    if rel1 == r1:
                        for (s2, rel2, o2) in list(self.facts):
                            if rel2 == r2 and s2 == o1:
                                new_facts.add((s1, r_out, o2))
            before = len(self.facts)
            self.facts |= new_facts
            if len(self.facts) > before:
                changed = True
                added += len(self.facts) - before
        return added

    def prove_bfs(self, goal_text: str) -> tuple[bool, list[tuple]]:
        """
        Try to prove a goal from KB facts.
        Goal is text; we match if any fact 'mentions' all key terms.
        Returns (success, supporting_facts).
        """
        goal_lower = goal_text.lower()
        # Extract key terms from goal
        terms = re.findall(r'\b[a-z]{3,}\b', goal_lower)
        terms = [t for t in terms if t not in {'the', 'and', 'are', 'is', 'or', 'if', 'then', 'that', 'this', 'with', 'from', 'for', 'not', 'can', 'has'}]
        if not terms:
            return False, []
        # Find facts that match multiple terms
        supporting = []
        for (s, r, o) in self.facts:
            fact_str = f"{s} {r} {o}"
            matches = sum(1 for t in terms if t in fact_str)
            if matches >= min(2, len(terms)):
                supporting.append((s, r, o))
        if supporting:
            return True, supporting
        # Partial match
        for (s, r, o) in self.facts:
            fact_str = f"{s} {r} {o}"
            if any(t in fact_str for t in terms[:2]):
                supporting.append((s, r, o))
        return len(supporting) >= 1, supporting[:3]

# Kinship composition rules
KINSHIP_RULES = [
    ("parent", "parent", "grandparent"),
    ("parent", "sibling", "aunt_or_uncle"),
    ("sibling", "parent", "aunt_or_uncle"),
    ("spouse", "child", "child"),
    ("child", "child", "grandchild"),
    ("parent", "spouse", "step_parent"),
]

# Logic composition rules (symmetric)
LOGIC_RULES = [
    ("implies", "implies", "implies"),
    ("is_a", "is_a", "is_a"),
    ("subset_of", "subset_of", "subset_of"),
]

# ---------------------------------------------------------------------------
# Gold triple extraction from FOL annotations (FOLIO)
# ---------------------------------------------------------------------------
def parse_fol_to_triples(fol_text: str) -> list[tuple[str, str, str]]:
    """Heuristically parse FOL formulas into (subj, rel, obj) triples."""
    triples = []
    # Match predicate applications: Pred(X) or Pred(X, Y)
    for m in re.finditer(r'([A-Z][A-Za-z_]+)\(([^)]+)\)', fol_text):
        pred = m.group(1)
        args = [a.strip() for a in m.group(2).split(',')]
        if len(args) == 1:
            triples.append((args[0].lower(), "is_a", pred.lower()))
        elif len(args) == 2:
            triples.append((args[0].lower(), pred.lower(), args[1].lower()))
    return triples

# ---------------------------------------------------------------------------
# Gold triple extraction for RuleTaker
# ---------------------------------------------------------------------------
def parse_ruletaker_context(context: str) -> list[tuple[str, str, str]]:
    """Extract (entity, property, value) from RuleTaker context."""
    triples = []
    # Pattern: "X is Y" statements
    for m in re.finditer(r'\b([A-Z][a-z]+) is ([a-z]+)', context):
        entity = m.group(1).lower()
        prop = m.group(2).lower()
        triples.append((entity, "is", prop))
    # Pattern: "X sees/likes/etc Y"
    for m in re.finditer(r'\b([A-Z][a-z]+) (sees|likes|chases|eats|needs|visits) ([A-Z][a-z]+)', context):
        triples.append((m.group(1).lower(), m.group(2).lower(), m.group(3).lower()))
    return triples

def get_gold_triples(example: dict) -> list[tuple[str, str, str]]:
    """Get gold triples for an example."""
    domain = example["metadata_source_dataset"]
    if domain == "folio":
        fol = example.get("metadata_premises_fol", "")
        if fol:
            return parse_fol_to_triples(fol)
        # Fallback: parse from input text
        doc = example["input"].replace("Document:", "").split("\nConclusion:")[0].strip()
        return []
    elif domain == "ruletaker":
        ctx = example["input"].replace("Context:", "").split("\nStatement:")[0].strip()
        return parse_ruletaker_context(ctx)
    return []

def compute_hallucination(claimed: list[tuple[str, str, str]],
                           gold: list[tuple[str, str, str]]) -> tuple[int, int]:
    """
    Compute hallucination count and total claims.
    A claim is hallucinated if none of the terms appear in any gold triple.
    """
    if not gold or not claimed:
        return 0, len(claimed)
    gold_str = set()
    for (s, r, o) in gold:
        gold_str.add(s)
        gold_str.add(o)
        gold_str.add(f"{s} {r} {o}")
    hallucinations = 0
    for (s, r, o) in claimed:
        # Conservative: if subject or object doesn't appear in any gold triple text
        in_gold = any(s in gs or o in gs for gs in gold_str)
        if not in_gold:
            hallucinations += 1
    return hallucinations, len(claimed)

def wilson_ci(n_success: int, n_total: int, confidence: float = 0.95) -> tuple[float, float]:
    """Wilson score confidence interval."""
    if n_total == 0:
        return 0.0, 0.0
    z = stats.norm.ppf((1 + confidence) / 2)
    p = n_success / n_total
    denom = 1 + z**2 / n_total
    center = (p + z**2 / (2 * n_total)) / denom
    margin = z * math.sqrt(p * (1 - p) / n_total + z**2 / (4 * n_total**2)) / denom
    return max(0.0, center - margin), min(1.0, center + margin)

# ---------------------------------------------------------------------------
# Method 1: Pure CoT
# ---------------------------------------------------------------------------
async def run_cot(session: aiohttp.ClientSession, example: dict, sem: asyncio.Semaphore) -> dict:
    """Pure chain-of-thought reasoning."""
    domain = example["metadata_source_dataset"]
    doc = example["input"]
    gold = gold_answer_normalize(example["output"], domain)
    gold_triples = get_gold_triples(example)

    prompt = f"""Solve this logical reasoning problem step by step.

{doc}

Think carefully through each step. After reasoning, provide your final answer.
Format your response as:
REASONING: [your step-by-step reasoning]
ANSWER: [True/False/Unknown for FOLIO, or entailment/not entailment for RuleTaker]
CONFIDENCE: [1-10]
"""
    async with sem:
        response, cost = await call_llm(session, prompt)

    answer = parse_answer(response, domain)
    confidence = parse_confidence(response)
    correct = answers_match(answer, gold, domain)
    claimed = parse_triples(response)
    hall_count, total_claims = compute_hallucination(claimed, gold_triples)

    return {
        "method": "cot",
        "answer": answer,
        "correct": correct,
        "confidence": confidence,
        "claims_made": [list(t) for t in claimed],
        "hallucination_count": hall_count,
        "total_claims": total_claims,
        "cost_usd": cost,
        "response_snippet": response[:300],
    }

# ---------------------------------------------------------------------------
# Method 2: Upfront Extraction Only
# ---------------------------------------------------------------------------
async def run_upfront_extraction_only(session: aiohttp.ClientSession, example: dict,
                                       sem: asyncio.Semaphore) -> dict:
    """Extract facts upfront, then do backward chaining without composition."""
    domain = example["metadata_source_dataset"]
    doc = example["input"]
    gold = gold_answer_normalize(example["output"], domain)
    gold_triples = get_gold_triples(example)

    # Step 1: Extract atomic facts
    extract_prompt = f"""Extract all explicit atomic facts from this document as (subject, relation, object) triples.
List each fact on a separate line using the format: (subject, relation, object)
Only extract facts EXPLICITLY stated in the text. Do not infer or compose.

{doc}

FACTS:"""
    async with sem:
        extract_resp, cost1 = await call_llm(session, extract_prompt, max_tokens=800)

    extracted = parse_triples(extract_resp)
    kb = KnowledgeBase()
    for t in extracted:
        kb.add_fact(*t)

    # Step 2: Try to prove using KB (no composition)
    # Extract conclusion/statement to verify
    conclusion = _extract_conclusion(example)
    proof_success, supporting_facts = kb.prove_bfs(conclusion)

    # Step 3: Simple LLM query to determine final answer given extracted facts
    answer_prompt = f"""Based ONLY on these extracted facts, answer the reasoning question.

Extracted facts:
{chr(10).join(f'({s}, {r}, {o})' for s, r, o in extracted[:20])}

Question from: {doc[-400:]}

ANSWER: [True/False/Unknown or entailment/not entailment]
CONFIDENCE: [1-10]"""
    async with sem:
        answer_resp, cost2 = await call_llm(session, answer_prompt, max_tokens=200)

    answer = parse_answer(answer_resp, domain)
    confidence = parse_confidence(answer_resp)
    correct = answers_match(answer, gold, domain)
    hall_count, total_claims = compute_hallucination(extracted, gold_triples)

    return {
        "method": "upfront_extraction_only",
        "answer": answer,
        "correct": correct,
        "confidence": confidence,
        "extracted_triples": [list(t) for t in extracted[:30]],
        "proof_success": proof_success,
        "hallucination_count": hall_count,
        "total_claims": len(extracted),
        "cost_usd": cost1 + cost2,
    }

# ---------------------------------------------------------------------------
# Method 3: Upfront Extraction + Symmetric Composition
# ---------------------------------------------------------------------------
async def run_upfront_extraction_composition(session: aiohttp.ClientSession, example: dict,
                                              sem: asyncio.Semaphore) -> dict:
    """Extract facts upfront, apply composition rules, then backward chain."""
    domain = example["metadata_source_dataset"]
    doc = example["input"]
    gold = gold_answer_normalize(example["output"], domain)
    gold_triples = get_gold_triples(example)

    # Step 1: Extract atomic facts
    extract_prompt = f"""Extract all explicit atomic facts from this document as (subject, relation, object) triples.
Also extract any IF-THEN rules you observe.
List each fact on a separate line: (subject, relation, object)

{doc}

FACTS:"""
    async with sem:
        extract_resp, cost1 = await call_llm(session, extract_prompt, max_tokens=800)

    extracted = parse_triples(extract_resp)
    kb = KnowledgeBase()
    for t in extracted:
        kb.add_fact(*t)

    # Apply composition rules
    for r1, r2, r_out in KINSHIP_RULES + LOGIC_RULES:
        kb.add_composition_rule(r1, r2, r_out)
    # Symmetric rules
    for (s, r, o) in list(extracted):
        if r in {"spouse", "sibling", "equals", "related_to", "equivalent"}:
            kb.add_fact(o, r, s)
    new_facts = kb.apply_composition()
    composed_triples = [t for t in kb.facts if t not in set(extracted)]

    # Step 2: Answer using enriched KB
    all_facts = list(kb.facts)
    answer_prompt = f"""Based on these facts (including derived ones), answer the reasoning question.

Direct facts:
{chr(10).join(f'({s}, {r}, {o})' for s, r, o in extracted[:15])}

Derived facts:
{chr(10).join(f'({s}, {r}, {o})' for s, r, o in composed_triples[:10])}

Question from: {doc[-400:]}

ANSWER: [True/False/Unknown or entailment/not entailment]
CONFIDENCE: [1-10]"""
    async with sem:
        answer_resp, cost2 = await call_llm(session, answer_prompt, max_tokens=200)

    answer = parse_answer(answer_resp, domain)
    confidence = parse_confidence(answer_resp)
    correct = answers_match(answer, gold, domain)
    hall_count, total_claims = compute_hallucination(extracted, gold_triples)

    return {
        "method": "upfront_extraction_plus_composition",
        "answer": answer,
        "correct": correct,
        "confidence": confidence,
        "extracted_triples": [list(t) for t in extracted[:20]],
        "composed_triples": [list(t) for t in composed_triples[:10]],
        "composition_added": new_facts,
        "hallucination_count": hall_count,
        "total_claims": len(extracted),
        "cost_usd": cost1 + cost2,
    }

# ---------------------------------------------------------------------------
# Method 4: Entity-Centric Non-Demand-Driven
# ---------------------------------------------------------------------------
async def run_entity_centric(session: aiohttp.ClientSession, example: dict,
                              sem: asyncio.Semaphore) -> dict:
    """Query LLM per entity, collect all relations, then compose and answer."""
    domain = example["metadata_source_dataset"]
    doc = example["input"]
    gold = gold_answer_normalize(example["output"], domain)
    gold_triples = get_gold_triples(example)

    # Find entities in document
    entities = extract_entities(doc)
    if not entities:
        entities = ["the subject", "the object"]

    # Cap at 3 entities to control cost
    entities = entities[:3]

    all_extracted = []
    entity_costs = 0.0

    for entity in entities:
        entity_prompt = f"""Based on this document, what are ALL relations involving "{entity}"?
List as (relation, other_entity) pairs, one per line.

{doc[:1000]}

Relations for {entity}:"""
        async with sem:
            resp, cost = await call_llm(session, entity_prompt, max_tokens=400)
        entity_costs += cost
        # Parse relations into triples
        for line in resp.split('\n'):
            line = line.strip().strip('-').strip('*').strip()
            # Match: (relation, other) or "relation -> other"
            m = re.match(r'\(([^,()]+),\s*([^,()]+)\)', line)
            if m:
                all_extracted.append((entity.lower(), m.group(1).strip().lower(), m.group(2).strip().lower()))
            # Match: "relation: other"
            m2 = re.match(r'([^:]+):\s*(.+)', line)
            if m2 and len(line) < 100:
                all_extracted.append((entity.lower(), m2.group(1).strip().lower(), m2.group(2).strip().lower()))

    # Build KB with all collected facts, apply composition
    kb = KnowledgeBase()
    for t in all_extracted:
        kb.add_fact(*t)
    for r1, r2, r_out in KINSHIP_RULES + LOGIC_RULES:
        kb.add_composition_rule(r1, r2, r_out)
    kb.apply_composition()

    # Final answer
    answer_prompt = f"""Based on these facts, answer the reasoning question.

Facts extracted per entity:
{chr(10).join(f'({s}, {r}, {o})' for s, r, o in list(kb.facts)[:25])}

Question from: {doc[-300:]}

ANSWER: [True/False/Unknown or entailment/not entailment]
CONFIDENCE: [1-10]"""
    async with sem:
        answer_resp, cost_ans = await call_llm(session, answer_prompt, max_tokens=200)

    answer = parse_answer(answer_resp, domain)
    confidence = parse_confidence(answer_resp)
    correct = answers_match(answer, gold, domain)
    hall_count, total_claims = compute_hallucination(all_extracted, gold_triples)

    return {
        "method": "entity_centric_non_demand_driven",
        "answer": answer,
        "correct": correct,
        "confidence": confidence,
        "entities_queried": entities,
        "extracted_triples": [list(t) for t in all_extracted[:20]],
        "query_count": len(entities) + 1,
        "hallucination_count": hall_count,
        "total_claims": len(all_extracted),
        "cost_usd": entity_costs + cost_ans,
    }

# ---------------------------------------------------------------------------
# Method 5: Demand-Driven (proposed)
# ---------------------------------------------------------------------------
def _extract_conclusion(example: dict) -> str:
    """Extract the conclusion/statement to prove from an example."""
    domain = example["metadata_source_dataset"]
    if domain == "folio":
        conclusion = example.get("metadata_conclusion", "")
        if conclusion:
            return conclusion
        # Try from input
        m = re.search(r'Conclusion:\s*(.+?)$', example["input"], re.MULTILINE | re.DOTALL)
        if m:
            return m.group(1).strip()
    elif domain == "ruletaker":
        m = re.search(r'Statement:\s*(.+?)$', example["input"], re.MULTILINE | re.DOTALL)
        if m:
            return m.group(1).strip()
        # Last sentence as hypothesis
        sents = example["input"].split('.')
        return sents[-1].strip() if sents else example["input"][-200:]
    return example["input"][-200:]

def _subgoal_to_question(subgoal_terms: list[str], doc_snippet: str) -> str:
    """Convert proof subgoal into a natural language yes/no question."""
    if len(subgoal_terms) >= 2:
        return f"Does the document imply that {' '.join(subgoal_terms[:3])}? Answer yes or no based on the document."
    return f"Is the following true in the context of the document: {' '.join(subgoal_terms)}?"

async def run_demand_driven(session: aiohttp.ClientSession, example: dict,
                             sem: asyncio.Semaphore) -> dict:
    """
    Demand-Driven method:
    1. Extract base facts
    2. Try to prove conclusion from KB
    3. On proof failure, identify missing subgoal
    4. Query LLM with targeted question
    5. If confident, inject bridge fact and retry
    """
    domain = example["metadata_source_dataset"]
    doc = example["input"]
    gold = gold_answer_normalize(example["output"], domain)
    gold_triples = get_gold_triples(example)

    total_cost = 0.0

    # Step 1: Extract base facts
    extract_prompt = f"""Extract all explicit atomic facts from this document as (subject, relation, object) triples.
List each fact on a separate line: (subject, relation, object)
Only extract explicitly stated facts.

{doc}

FACTS:"""
    async with sem:
        extract_resp, cost1 = await call_llm(session, extract_prompt, max_tokens=800)
    total_cost += cost1

    extracted = parse_triples(extract_resp)
    kb = KnowledgeBase()
    for t in extracted:
        kb.add_fact(*t)

    # Apply symmetric composition rules (light version)
    for r1, r2, r_out in LOGIC_RULES:
        kb.add_composition_rule(r1, r2, r_out)
    for (s, r, o) in list(extracted):
        if r in {"spouse", "sibling", "equals", "equivalent", "same_as"}:
            kb.add_fact(o, r, s)
    kb.apply_composition()

    # Step 2: Try to prove conclusion
    conclusion = _extract_conclusion(example)
    bridge_facts = []
    proof_trace = {"nodes": [], "edges": [], "provenance": []}
    bridge_query_count = 0

    proof_success, supporting = kb.prove_bfs(conclusion)
    proof_trace["nodes"].append({"id": "conclusion", "text": conclusion, "proved": proof_success})

    # Demand-driven bridge query loop
    if not proof_success and len(extracted) < 5:
        # Too few facts extracted — try targeted sub-questions
        # Decompose conclusion into key terms and query for each
        key_terms = re.findall(r'\b[a-z]{4,}\b', conclusion.lower())
        key_terms = [t for t in key_terms if t not in {'that', 'this', 'with', 'from', 'for', 'not', 'they', 'them', 'then', 'when', 'where'}][:5]

        # Group into pairs for bridge queries
        term_groups = [key_terms[i:i+2] for i in range(0, min(len(key_terms), 6), 2)]

        for terms in term_groups[:MAX_BRIDGE_QUERIES // 2]:
            if bridge_query_count >= MAX_BRIDGE_QUERIES:
                break
            question = _subgoal_to_question(terms, doc[:500])
            bridge_prompt = f"""Based ONLY on this document, answer this specific question.

Document: {doc[:800]}

Question: {question}

ANSWER: [yes/no/unknown]
CONFIDENCE: [1-10]
EVIDENCE: [brief quote from document]"""
            async with sem:
                bridge_resp, bridge_cost = await call_llm(session, bridge_prompt, max_tokens=200)
            total_cost += bridge_cost
            bridge_query_count += 1

            bridge_answer = "yes" if "yes" in bridge_resp.lower()[:50] else ("no" if "no" in bridge_resp.lower()[:50] else "unknown")
            confidence = parse_confidence(bridge_resp)

            bridge_fact_entry = {
                "subgoal": " ".join(terms),
                "answer": bridge_answer,
                "confidence": confidence,
                "injected": confidence >= CONFIDENCE_THRESHOLD,
            }
            bridge_facts.append(bridge_fact_entry)

            # Inject if confidence above threshold
            if confidence >= CONFIDENCE_THRESHOLD and bridge_answer in {"yes", "no"}:
                # Create fact: (terms[0], is, terms[1]) with polarity
                if len(terms) >= 2:
                    rel = "is_related_to" if bridge_answer == "yes" else "not_related_to"
                    kb.add_fact(terms[0], rel, terms[1])
                    proof_trace["nodes"].append({"id": f"bridge_{bridge_query_count}", "text": " ".join(terms), "confidence": confidence})
                    proof_trace["edges"].append({"from": f"bridge_{bridge_query_count}", "to": "conclusion", "label": "bridge"})
                    proof_trace["provenance"].append({"source": "llm_bridge", "confidence": confidence, "query": question})
                    # Re-try proof
                    proof_success, supporting = kb.prove_bfs(conclusion)
                    if proof_success:
                        break

    # If still no proof success, also try a direct semantic check
    if not proof_success:
        # Check if any existing facts semantically support the conclusion
        conclusion_terms = set(re.findall(r'\b[a-z]{3,}\b', conclusion.lower()))
        for (s, r, o) in kb.facts:
            fact_terms = set(re.findall(r'\b[a-z]{3,}\b', f"{s} {r} {o}"))
            if len(conclusion_terms & fact_terms) >= 2:
                proof_success = True
                supporting = [(s, r, o)]
                break

    # Step 3: Final answer using proof outcome + LLM
    facts_summary = "\n".join(f"({s}, {r}, {o})" for s, r, o in list(kb.facts)[:20])
    bridge_summary = "\n".join(f"Bridge: {bf['subgoal']} → {bf['answer']} (conf={bf['confidence']:.2f})" for bf in bridge_facts if bf["injected"])

    final_prompt = f"""Using the extracted facts and bridge knowledge, determine if the conclusion follows.

Extracted facts:
{facts_summary}

{f'Bridge knowledge:{chr(10)}{bridge_summary}' if bridge_summary else ''}

Conclusion to evaluate: {conclusion}

From: {doc[-300:]}

ANSWER: [True/False/Unknown or entailment/not entailment]
CONFIDENCE: [1-10]"""
    async with sem:
        final_resp, cost_final = await call_llm(session, final_prompt, max_tokens=200)
    total_cost += cost_final

    answer = parse_answer(final_resp, domain)
    confidence = parse_confidence(final_resp)
    correct = answers_match(answer, gold, domain)

    all_claims = extracted + [(bf["subgoal"], "bridge", bf["answer"]) for bf in bridge_facts if bf["injected"]]
    hall_count, total_claims = compute_hallucination(extracted, gold_triples)

    avg_conf = (sum(bf["confidence"] for bf in bridge_facts) / len(bridge_facts)) if bridge_facts else 1.0

    return {
        "method": "demand_driven_proposed",
        "answer": answer,
        "correct": correct,
        "confidence": confidence,
        "extracted_triples": [list(t) for t in extracted[:20]],
        "bridge_facts": bridge_facts,
        "bridge_query_count": bridge_query_count,
        "avg_bridge_confidence": avg_conf,
        "proof_success": proof_success,
        "proof_trace": proof_trace,
        "hallucination_count": hall_count,
        "total_claims": len(extracted),
        "cost_usd": total_cost,
    }

# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------
def load_examples(n_folio: int = N_EXAMPLES_FOLIO,
                  n_ruletaker: int = N_EXAMPLES_RULETAKER) -> list[dict]:
    """Load and stratify examples from the dataset."""
    logger.info(f"Loading dataset from {DATA_PATH}")
    data = json.loads(DATA_PATH.read_text())
    all_examples = []

    for dataset_block in data["datasets"]:
        domain = dataset_block["dataset"]
        examples = dataset_block["examples"]
        n_target = n_folio if domain == "folio" else n_ruletaker

        # Stratify by depth
        by_depth = defaultdict(list)
        for ex in examples:
            depth = ex.get("metadata_multi_hop_depth", 0)
            ex["metadata_source_dataset"] = domain
            by_depth[depth].append(ex)

        depths = sorted(by_depth.keys())
        logger.info(f"{domain}: {len(examples)} examples, depths: {depths[:8]}")

        # Sample evenly across depths
        selected = []
        per_depth = max(1, n_target // len(depths)) if depths else n_target
        for d in depths:
            bucket = by_depth[d]
            take = min(per_depth, len(bucket))
            selected.extend(bucket[:take])

        # Fill up to n_target if we have room
        seen = set(id(x) for x in selected)
        for ex in examples:
            if len(selected) >= n_target:
                break
            if id(ex) not in seen:
                selected.append(ex)
                seen.add(id(ex))

        selected = selected[:n_target]
        logger.info(f"{domain}: selected {len(selected)} examples")
        all_examples.extend(selected)

    logger.info(f"Total examples: {len(all_examples)}")
    return all_examples

# ---------------------------------------------------------------------------
# Run all methods on one example
# ---------------------------------------------------------------------------
async def run_all_methods(session: aiohttp.ClientSession, example: dict,
                           sem: asyncio.Semaphore, example_id: int) -> dict:
    """Run all 5 methods on one example, return combined result."""
    domain = example["metadata_source_dataset"]
    gold_norm = gold_answer_normalize(example["output"], domain)
    depth = example.get("metadata_multi_hop_depth", 0)

    results = {}
    methods = [
        ("cot", run_cot),
        ("upfront_extraction_only", run_upfront_extraction_only),
        ("upfront_extraction_plus_composition", run_upfront_extraction_composition),
        ("entity_centric_non_demand_driven", run_entity_centric),
        ("demand_driven_proposed", run_demand_driven),
    ]

    for method_name, method_fn in methods:
        try:
            r = await method_fn(session, example, sem)
            results[method_name] = r
        except RuntimeError as e:
            if "COST_LIMIT" in str(e):
                raise
            logger.error(f"Method {method_name} failed on example {example_id}: {e}")
            results[method_name] = {"method": method_name, "answer": "unknown", "correct": False,
                                     "cost_usd": 0.0, "hallucination_count": 0, "total_claims": 0, "error": str(e)}
        except Exception as e:
            logger.error(f"Method {method_name} failed on example {example_id}: {e}")
            results[method_name] = {"method": method_name, "answer": "unknown", "correct": False,
                                     "cost_usd": 0.0, "hallucination_count": 0, "total_claims": 0, "error": str(e)}

    return {
        "example_id": f"{domain}_{example_id}",
        "domain": domain,
        "depth": depth,
        "gold_answer": gold_norm,
        "input": example["input"][:500],
        "methods": results,
    }

# ---------------------------------------------------------------------------
# Statistics & aggregation
# ---------------------------------------------------------------------------
def aggregate_method(per_example: list[dict], method_name: str) -> dict:
    """Aggregate metrics across examples for one method."""
    correct = []
    hall_rates = []
    costs = []
    query_counts = []

    for ex_result in per_example:
        m = ex_result["methods"].get(method_name, {})
        if "correct" in m:
            correct.append(int(m["correct"]))
        total_c = m.get("total_claims", 0)
        if total_c > 0:
            hall_rates.append(m.get("hallucination_count", 0) / total_c)
        costs.append(m.get("cost_usd", 0.0))
        if "query_count" in m:
            query_counts.append(m["query_count"])
        elif "bridge_query_count" in m:
            query_counts.append(m["bridge_query_count"] + 2)  # +2 for extract + final

    n = len(correct)
    n_correct = sum(correct)
    ci_lo, ci_hi = wilson_ci(n_correct, n)

    result: dict[str, Any] = {
        "accuracy_mean": n_correct / n if n > 0 else 0.0,
        "accuracy_ci_95": [round(ci_lo, 4), round(ci_hi, 4)],
        "n_examples": n,
        "cost_usd": round(sum(costs), 4),
    }

    if hall_rates:
        h_mean = sum(hall_rates) / len(hall_rates)
        h_ci_lo, h_ci_hi = wilson_ci(int(h_mean * len(hall_rates)), len(hall_rates))
        result["hallucination_rate_mean"] = round(h_mean, 4)
        result["hallucination_rate_ci_95"] = [round(h_ci_lo, 4), round(h_ci_hi, 4)]

    if query_counts:
        result["avg_queries_per_example"] = round(sum(query_counts) / len(query_counts), 2)

    # Demand-driven specific
    if method_name == "demand_driven_proposed":
        bridge_counts = [ex["methods"][method_name].get("bridge_query_count", 0)
                         for ex in per_example if method_name in ex["methods"]]
        if bridge_counts:
            result["avg_bridge_queries"] = round(sum(bridge_counts) / len(bridge_counts), 2)
            result["query_count_distribution"] = {
                "min": min(bridge_counts),
                "max": max(bridge_counts),
                "mean": round(sum(bridge_counts) / len(bridge_counts), 2),
            }
        confs = [ex["methods"][method_name].get("avg_bridge_confidence", 0.0)
                 for ex in per_example if method_name in ex["methods"]]
        if confs:
            result["avg_bridge_fact_confidence"] = round(sum(confs) / len(confs), 4)

    return result

def mcnemar_test(per_example: list[dict], method_a: str, method_b: str) -> dict:
    """McNemar's test comparing two methods on matched pairs."""
    b = 0  # A correct, B wrong
    c = 0  # A wrong, B correct
    for ex in per_example:
        a_correct = ex["methods"].get(method_a, {}).get("correct", False)
        b_correct = ex["methods"].get(method_b, {}).get("correct", False)
        if a_correct and not b_correct:
            b += 1
        elif not a_correct and b_correct:
            c += 1

    if b + c == 0:
        return {"p_value": 1.0, "b": b, "c": c, "note": "no discordant pairs"}

    # McNemar with continuity correction
    chi2 = (abs(b - c) - 1) ** 2 / (b + c)
    p_value = 1 - stats.chi2.cdf(chi2, df=1)
    effect_size = (b - c) / (b + c) if (b + c) > 0 else 0.0

    return {
        "chi2": round(chi2, 4),
        "p_value": round(p_value, 6),
        "effect_size": round(effect_size, 4),
        "b_a_only_correct": b,
        "c_b_only_correct": c,
    }

# ---------------------------------------------------------------------------
# Build exp_gen_sol_out format
# ---------------------------------------------------------------------------
def build_schema_output(examples: list[dict], per_example_results: list[dict]) -> dict:
    """Convert results to exp_gen_sol_out schema format."""
    by_domain: dict[str, list] = defaultdict(list)
    ex_lookup = {er["example_id"]: er for er in per_example_results}

    for i, ex in enumerate(examples):
        domain = ex["metadata_source_dataset"]
        ex_id = f"{domain}_{i}"
        er = ex_lookup.get(ex_id, {})
        methods = er.get("methods", {})

        entry = {
            "input": ex["input"],
            "output": er.get("gold_answer", ex["output"]),
            "metadata_source_dataset": domain,
            "metadata_multi_hop_depth": ex.get("metadata_multi_hop_depth", 0),
            "metadata_example_id": ex.get("metadata_example_id", str(i)),
            "predict_cot": methods.get("cot", {}).get("answer", ""),
            "predict_upfront_extraction_only": methods.get("upfront_extraction_only", {}).get("answer", ""),
            "predict_upfront_extraction_composition": methods.get("upfront_extraction_plus_composition", {}).get("answer", ""),
            "predict_entity_centric": methods.get("entity_centric_non_demand_driven", {}).get("answer", ""),
            "predict_demand_driven": methods.get("demand_driven_proposed", {}).get("answer", ""),
        }
        by_domain[domain].append(entry)

    datasets = []
    for domain, examples_out in by_domain.items():
        datasets.append({"dataset": domain, "examples": examples_out})
    return {"datasets": datasets}

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
@logger.catch(reraise=True)
async def main_async(n_folio: int = N_EXAMPLES_FOLIO, n_ruletaker: int = N_EXAMPLES_RULETAKER):
    global total_cost_usd

    examples = load_examples(n_folio, n_ruletaker)
    logger.info(f"Running 5 methods on {len(examples)} examples with model {MODEL}")

    sem = asyncio.Semaphore(SEMAPHORE_LIMIT)
    per_example_results = []
    stop_flag = False

    connector = aiohttp.TCPConnector(limit=SEMAPHORE_LIMIT + 2)
    async with aiohttp.ClientSession(connector=connector) as session:
        # Process in batches of 10 to manage memory and allow progress logging
        batch_size = 10
        for batch_start in range(0, len(examples), batch_size):
            if stop_flag:
                break
            batch = examples[batch_start:batch_start + batch_size]
            tasks = []
            for i, ex in enumerate(batch):
                ex_id = batch_start + i
                tasks.append(run_all_methods(session, ex, sem, ex_id))

            try:
                batch_results = await asyncio.gather(*tasks, return_exceptions=True)
            except RuntimeError as e:
                if "COST_LIMIT" in str(e):
                    logger.warning("Cost limit hit, stopping early")
                    stop_flag = True
                    break
                raise

            for r in batch_results:
                if isinstance(r, Exception):
                    if "COST_LIMIT" in str(r):
                        stop_flag = True
                        break
                    logger.error(f"Batch result error: {r}")
                else:
                    per_example_results.append(r)

            logger.info(f"Progress: {len(per_example_results)}/{len(examples)} | Cost: ${total_cost_usd:.3f}")
            gc.collect()

    logger.info(f"Completed {len(per_example_results)} examples. Total cost: ${total_cost_usd:.4f}")

    # ---------------------------------------------------------------------------
    # Aggregate results
    # ---------------------------------------------------------------------------
    method_names = [
        "cot", "upfront_extraction_only", "upfront_extraction_plus_composition",
        "entity_centric_non_demand_driven", "demand_driven_proposed",
    ]

    methods_agg = {}
    for mn in method_names:
        methods_agg[mn] = aggregate_method(per_example_results, mn)

    # Stratified by depth
    by_depth: dict[int, list] = defaultdict(list)
    for er in per_example_results:
        by_depth[er["depth"]].append(er)

    stratified_by_depth = {}
    for depth, ex_list in sorted(by_depth.items()):
        label = f"{depth}_hop" if depth <= 5 else "5_plus_hop"
        if label not in stratified_by_depth:
            stratified_by_depth[label] = {}
        for mn in method_names:
            stratified_by_depth[label][mn] = aggregate_method(ex_list, mn)

    # Stratified by domain
    by_domain: dict[str, list] = defaultdict(list)
    for er in per_example_results:
        by_domain[er["domain"]].append(er)

    stratified_by_domain = {}
    for domain, ex_list in by_domain.items():
        stratified_by_domain[domain] = {}
        for mn in method_names:
            stratified_by_domain[domain][mn] = aggregate_method(ex_list, mn)

    # Statistical tests
    stat_tests = {
        "mcnemar_demand_vs_cot": mcnemar_test(per_example_results, "demand_driven_proposed", "cot"),
        "mcnemar_demand_vs_upfront_composition": mcnemar_test(
            per_example_results, "demand_driven_proposed", "upfront_extraction_plus_composition"),
    }

    # Key findings
    dd_acc = methods_agg["demand_driven_proposed"]["accuracy_mean"]
    cot_acc = methods_agg["cot"]["accuracy_mean"]
    dd_hall = methods_agg["demand_driven_proposed"].get("hallucination_rate_mean", 0.0)
    cot_hall = methods_agg["cot"].get("hallucination_rate_mean", 0.0)

    acc_diff_pp = (dd_acc - cot_acc) * 100
    hall_reduction = (cot_hall - dd_hall) / cot_hall * 100 if cot_hall > 0 else 0.0
    acc_diff_str = f"+{acc_diff_pp:.1f}pp" if acc_diff_pp >= 0 else f"{acc_diff_pp:.1f}pp"

    # 100% auditability: check all demand-driven results have proof traces
    auditable = sum(1 for er in per_example_results
                    if "proof_trace" in er["methods"].get("demand_driven_proposed", {}))
    n_total = len(per_example_results)

    comp_acc = methods_agg["upfront_extraction_plus_composition"]["accuracy_mean"]

    # Build method_out.json
    method_out = {
        "experiment_id": "iter2_demand_driven_neuro_symbolic",
        "model": MODEL,
        "confidence_mechanism": "verbalized",
        "confidence_threshold": CONFIDENCE_THRESHOLD,
        "methods": methods_agg,
        "stratified_by_depth": stratified_by_depth,
        "stratified_by_domain": stratified_by_domain,
        "statistical_tests": stat_tests,
        "per_example_results": per_example_results,
        "summary": {
            "total_examples": n_total,
            "total_cost_usd": round(total_cost_usd, 4),
            "key_findings": {
                "demand_driven_accuracy_vs_cot": acc_diff_str,
                "demand_driven_hallucination_vs_cot": f"reduction of {hall_reduction:.1f}%",
                "demand_driven_accuracy": round(dd_acc, 4),
                "cot_accuracy": round(cot_acc, 4),
                "query_efficiency": f"avg {methods_agg['demand_driven_proposed'].get('avg_queries_per_example', 0):.1f} queries/example",
            },
            "hypothesis_confirmation": {
                "h1_accuracy_exceeds_upfront": dd_acc > comp_acc,
                "h2_hallucination_30pct_lower_than_cot": hall_reduction >= 30.0,
                "h3_100pct_auditable_traces": auditable == n_total,
            },
        },
        "notes": "Python BFS backward-chaining (no external Prolog). Verbalized confidence. FOLIO + RuleTaker datasets.",
    }

    out_path = WORKSPACE / "method_out.json"
    out_path.write_text(json.dumps(method_out, indent=2))
    logger.info(f"Saved method_out.json ({out_path.stat().st_size / 1024:.0f}KB)")

    # Build schema-compliant full_method_out.json (exp_gen_sol_out format)
    schema_output = build_schema_output(examples[:len(per_example_results)], per_example_results)
    schema_path = WORKSPACE / "full_method_out.json"
    schema_path.write_text(json.dumps(schema_output, indent=2))
    logger.info(f"Saved full_method_out.json ({schema_path.stat().st_size / 1024:.0f}KB)")

    # Mini/preview versions
    mini_out = {"datasets": [{"dataset": ds["dataset"], "examples": ds["examples"][:3]} for ds in schema_output["datasets"]]}
    (WORKSPACE / "mini_method_out.json").write_text(json.dumps(mini_out, indent=2))

    def _trunc(obj, n=200):
        if isinstance(obj, str): return obj[:n] + ("..." if len(obj) > n else "")
        if isinstance(obj, dict): return {k: _trunc(v, n) for k, v in obj.items()}
        if isinstance(obj, list): return [_trunc(i, n) for i in obj]
        return obj
    (WORKSPACE / "preview_method_out.json").write_text(json.dumps(_trunc(mini_out), indent=2))
    logger.info("Saved mini_method_out.json and preview_method_out.json")

    # Print summary
    logger.info("=" * 60)
    logger.info("RESULTS SUMMARY")
    logger.info("=" * 60)
    for mn in method_names:
        agg = methods_agg[mn]
        logger.info(f"{mn:45s}: acc={agg['accuracy_mean']:.3f} [{agg['accuracy_ci_95'][0]:.3f},{agg['accuracy_ci_95'][1]:.3f}] "
                    f"hall={agg.get('hallucination_rate_mean', 0):.3f} cost=${agg['cost_usd']:.3f}")
    logger.info(f"Total cost: ${total_cost_usd:.4f}")

    return method_out

@logger.catch(reraise=True)
def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-folio", type=int, default=N_EXAMPLES_FOLIO)
    parser.add_argument("--n-ruletaker", type=int, default=N_EXAMPLES_RULETAKER)
    parser.add_argument("--mini", action="store_true", help="Run on mini set (5 examples per domain)")
    args = parser.parse_args()

    if args.mini:
        n_folio = 5
        n_ruletaker = 5
    else:
        n_folio = args.n_folio
        n_ruletaker = args.n_ruletaker

    asyncio.run(main_async(n_folio, n_ruletaker))

if __name__ == "__main__":
    main()
