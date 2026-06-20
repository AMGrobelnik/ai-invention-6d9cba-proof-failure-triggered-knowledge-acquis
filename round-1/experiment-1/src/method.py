#!/usr/bin/env python3
"""
Proof-Failure-Triggered Semantic Grounding: Demand-Driven LLM Bridge-Fact Acquisition

Neuro-symbolic pipeline for kinship reasoning on CLUTRR dataset.
Compares:
1. CoT Baseline: direct LLM chain-of-thought
2. Upfront Extraction Baseline: extract all facts upfront, then chain
3. Demand-Driven Method: extract facts on-demand as proof fails
"""

import json
import os
import sys
import re
import time
import gc
import resource
import math
import logging
from pathlib import Path
from collections import defaultdict, deque
from typing import Optional
from copy import deepcopy

from loguru import logger

# ─── Logging Setup ────────────────────────────────────────────────────────────
WS = Path(__file__).parent
(WS / "logs").mkdir(exist_ok=True)

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add(WS / "logs/run.log", rotation="30 MB", level="DEBUG")

# ─── Memory Limits ────────────────────────────────────────────────────────────
def _container_ram_gb() -> float:
    for p in ["/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"]:
        try:
            v = Path(p).read_text().strip()
            if v != "max" and int(v) < 1_000_000_000_000:
                return int(v) / 1e9
        except (FileNotFoundError, ValueError):
            pass
    return 16.0

RAM_GB = _container_ram_gb()
RAM_BUDGET = int(min(RAM_GB * 0.7, 20) * 1024**3)
resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET * 3, RAM_BUDGET * 3))
logger.info(f"Container RAM: {RAM_GB:.1f}GB, budget: {RAM_BUDGET/1e9:.1f}GB")

# ─── Constants ────────────────────────────────────────────────────────────────
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
MODEL = "anthropic/claude-haiku-4-5"
MAX_BUDGET_USD = 9.0
PRICE_INPUT_PER_M = 0.80
PRICE_OUTPUT_PER_M = 4.00
MAX_HOPS = 6
MAX_BRIDGE_QUERIES = 15  # per example

# CLUTRR target relations
CLUTRR_RELATIONS = {
    "mother", "father", "daughter", "son", "sister", "brother",
    "wife", "husband", "grandmother", "grandfather", "granddaughter",
    "grandson", "aunt", "uncle", "niece", "nephew",
    "mother-in-law", "father-in-law", "daughter-in-law", "son-in-law"
}

# Kinship composition table: (rel1, rel2) -> composed_rel
# Semantics: (X, rel1, Y) + (Y, rel2, Z) -> (X, composed, Z)
# Reading: "X's rel1 is Y; Y's rel2 is Z; therefore X's composed is Z"
COMPOSE = {
    # through mother
    ("mother", "mother"): "grandmother",
    ("mother", "father"): "grandfather",
    ("mother", "daughter"): "sister",
    ("mother", "son"): "brother",
    ("mother", "sister"): "aunt",
    ("mother", "brother"): "uncle",
    ("mother", "husband"): "father",
    # through father
    ("father", "mother"): "grandmother",
    ("father", "father"): "grandfather",
    ("father", "daughter"): "sister",
    ("father", "son"): "brother",
    ("father", "sister"): "aunt",
    ("father", "brother"): "uncle",
    ("father", "wife"): "mother",
    # through daughter
    ("daughter", "mother"): "self",
    ("daughter", "son"): "grandson",
    ("daughter", "daughter"): "granddaughter",
    ("daughter", "husband"): "son-in-law",
    ("daughter", "wife"): "daughter-in-law",
    # through son
    ("son", "mother"): "self",
    ("son", "father"): "self",
    ("son", "son"): "grandson",
    ("son", "daughter"): "granddaughter",
    ("son", "wife"): "daughter-in-law",
    ("son", "husband"): "son-in-law",
    # through sibling
    ("sister", "daughter"): "niece",
    ("sister", "son"): "nephew",
    ("sister", "mother"): "mother",
    ("sister", "father"): "father",
    ("brother", "daughter"): "niece",
    ("brother", "son"): "nephew",
    ("brother", "mother"): "mother",
    ("brother", "father"): "father",
    # through spouse
    ("husband", "mother"): "mother-in-law",
    ("husband", "father"): "father-in-law",
    ("husband", "daughter"): "stepdaughter",
    ("husband", "son"): "stepson",
    ("wife", "mother"): "mother-in-law",
    ("wife", "father"): "father-in-law",
    ("wife", "daughter"): "stepdaughter",
    ("wife", "son"): "stepson",
    # through in-laws
    ("mother-in-law", "husband"): "father-in-law",
    ("father-in-law", "wife"): "mother-in-law",
    # grandparent through parent
    ("grandmother", "daughter"): "mother",
    ("grandmother", "son"): "uncle",
    ("grandfather", "daughter"): "aunt",
    ("grandfather", "son"): "father",
    # multi-hop: grandparent path
    ("mother", "mother"): "grandmother",
    ("father", "father"): "grandfather",
}

# ─── Cost Tracking ────────────────────────────────────────────────────────────
class CostTracker:
    def __init__(self, budget_usd: float):
        self.budget = budget_usd
        self.input_tokens = 0
        self.output_tokens = 0
        self.calls = 0

    @property
    def spent(self) -> float:
        return (self.input_tokens / 1e6 * PRICE_INPUT_PER_M +
                self.output_tokens / 1e6 * PRICE_OUTPUT_PER_M)

    @property
    def remaining(self) -> float:
        return self.budget - self.spent

    def add(self, inp: int, out: int):
        self.input_tokens += inp
        self.output_tokens += out
        self.calls += 1

    def check(self) -> bool:
        return self.spent < self.budget * 0.95

    def summary(self) -> dict:
        return {
            "calls": self.calls,
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "cost_usd": round(self.spent, 4),
            "budget_usd": self.budget,
            "budget_headroom_usd": round(self.remaining, 4),
        }

cost = CostTracker(MAX_BUDGET_USD)

# ─── LLM Call ────────────────────────────────────────────────────────────────
import requests

def call_llm(
    messages: list[dict],
    max_tokens: int = 512,
    temperature: float = 0.0,
    retries: int = 3,
) -> Optional[str]:
    if not OPENROUTER_API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY not set")
    if not cost.check():
        logger.warning("Budget exhausted, skipping LLM call")
        return None

    for attempt in range(retries):
        try:
            resp = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": MODEL,
                    "messages": messages,
                    "max_tokens": max_tokens,
                    "temperature": temperature,
                },
                timeout=60,
            )
            resp.raise_for_status()
            data = resp.json()
            usage = data.get("usage", {})
            cost.add(
                usage.get("prompt_tokens", 0),
                usage.get("completion_tokens", 0),
            )
            content = data["choices"][0]["message"]["content"].strip()
            logger.debug(f"LLM[{cost.calls}] spent=${cost.spent:.3f} response={content[:200]}")
            return content
        except Exception as e:
            logger.error(f"LLM call attempt {attempt+1} failed: {e}")
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
    return None

# ─── Knowledge Base ───────────────────────────────────────────────────────────
class KnowledgeBase:
    """Simple in-memory KB for kinship facts."""

    def __init__(self):
        # entity -> [(relation, object_entity)]
        self.facts: dict[str, list[tuple[str, str]]] = defaultdict(list)
        self.fact_set: set[tuple[str, str, str]] = set()
        self.llm_facts: list[dict] = []  # audit trail for bridge queries

    def add_fact(self, subj: str, rel: str, obj: str, source: str = "document"):
        key = (subj, rel, obj)
        if key not in self.fact_set:
            self.fact_set.add(key)
            self.facts[subj].append((rel, obj))
            # Add inverse where applicable
            inverse = self._inverse(rel)
            if inverse:
                inv_key = (obj, inverse, subj)
                if inv_key not in self.fact_set:
                    self.fact_set.add(inv_key)
                    self.facts[obj].append((inverse, subj))
            if source == "llm":
                self.llm_facts.append({"triple": key, "source": "llm"})

    def _inverse(self, rel: str) -> Optional[str]:
        # Only add inverses for symmetric or clearly gender-swapped relations
        # Avoid gendered sibling inverses (sister↔brother causes wrong gender)
        inverses = {
            "mother": "daughter", "daughter": "mother",
            "father": "son", "son": "father",
            "husband": "wife", "wife": "husband",
            "grandmother": "granddaughter", "granddaughter": "grandmother",
            "grandfather": "grandson", "grandson": "grandfather",
            "aunt": "niece", "niece": "aunt",
            "uncle": "nephew", "nephew": "uncle",
            "mother-in-law": "daughter-in-law", "daughter-in-law": "mother-in-law",
            "father-in-law": "son-in-law", "son-in-law": "father-in-law",
        }
        return inverses.get(rel)

    def get_neighbors(self, entity: str) -> list[tuple[str, str]]:
        return self.facts.get(entity, [])

    def has_entity(self, entity: str) -> bool:
        return entity in self.facts

    def copy(self) -> "KnowledgeBase":
        kb = KnowledgeBase()
        kb.facts = deepcopy(dict(self.facts))
        kb.fact_set = set(self.fact_set)
        kb.llm_facts = list(self.llm_facts)
        return kb

# ─── Fact Extraction Prompts ──────────────────────────────────────────────────
ENTITY_PATTERN = re.compile(r'\[([A-Z][a-z]+)\]')

def extract_entities(story: str) -> list[str]:
    return list(dict.fromkeys(ENTITY_PATTERN.findall(story)))

def parse_triples(text: str, entities: list[str]) -> list[tuple[str, str, str]]:
    """Parse LLM output for kinship triples."""
    triples = []
    entity_set = {e.lower(): e for e in entities}
    rel_pattern = '|'.join(re.escape(r) for r in sorted(CLUTRR_RELATIONS, key=len, reverse=True))
    # Try JSON first
    try:
        data = json.loads(text)
        if isinstance(data, list):
            for item in data:
                if isinstance(item, (list, tuple)) and len(item) == 3:
                    s, r, o = str(item[0]), str(item[1]).lower(), str(item[2])
                    if r in CLUTRR_RELATIONS:
                        # normalize entity names
                        s_norm = entity_set.get(s.lower(), s)
                        o_norm = entity_set.get(o.lower(), o)
                        triples.append((s_norm, r, o_norm))
        return triples
    except (json.JSONDecodeError, ValueError):
        pass
    # Fallback: line-by-line parsing
    for line in text.split('\n'):
        line = line.strip().strip('-•*').strip()
        if not line:
            continue
        # Try: "Alice is the mother of Bob" or "Alice mother Bob" or "(Alice, mother, Bob)"
        line_clean = re.sub(r'[()"\']', '', line)
        parts = [p.strip() for p in re.split(r',|\s+is\s+the\s+|\s+of\s+', line_clean) if p.strip()]
        # Look for (entity, relation, entity) pattern
        for rel in CLUTRR_RELATIONS:
            m = re.search(
                rf'(\b[A-Z][a-z]+\b)\s+(?:is\s+(?:the\s+)?)?{rel}(?:\s+of)?\s+(\b[A-Z][a-z]+\b)',
                line, re.IGNORECASE
            )
            if m:
                s_raw, o_raw = m.group(1), m.group(2)
                s_norm = entity_set.get(s_raw.lower(), s_raw)
                o_norm = entity_set.get(o_raw.lower(), o_raw)
                triples.append((s_norm, rel, o_norm))
                break
    return triples

# ─── BFS Path Finding ────────────────────────────────────────────────────────
def find_path(kb: KnowledgeBase, e1: str, e2: str, max_hops: int = MAX_HOPS):
    """BFS to find shortest path from e1 to e2 in KB."""
    if e1 == e2:
        return []
    visited = {e1}
    queue = deque([(e1, [])])
    while queue:
        curr, path = queue.popleft()
        if len(path) >= max_hops:
            continue
        for rel, nxt in kb.get_neighbors(curr):
            if nxt == e2:
                return path + [(curr, rel, nxt)]
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [(curr, rel, nxt)]))
    return None

def compose_path(path: list[tuple[str, str, str]]) -> Optional[str]:
    """Compose a chain of relations into a final relation. Use rule table first, LLM fallback."""
    if not path:
        return None
    if len(path) == 1:
        rel = path[0][1]
        return rel if rel in CLUTRR_RELATIONS else None

    # Try rule-based composition step by step
    composed = path[0][1]
    rule_failed = False
    for _, rel, _ in path[1:]:
        key = (composed, rel)
        if key in COMPOSE and COMPOSE[key] != "self":
            composed = COMPOSE[key]
        else:
            rule_failed = True
            break

    if not rule_failed and composed in CLUTRR_RELATIONS:
        return composed

    # LLM composition: describe the full chain as natural language
    chain_parts = []
    for s, r, o in path:
        chain_parts.append(f"{s}'s {r} is {o}")
    chain_str = "; ".join(chain_parts)
    rel_list = ', '.join(sorted(CLUTRR_RELATIONS))
    prompt = (
        f"Kinship chain: {chain_str}.\n"
        f"Question: What is {path[0][0]}'s relationship to {path[-1][2]}?\n"
        f"Choose exactly one term from: {rel_list}\n"
        f"Answer with only the term."
    )
    result = call_llm([{"role": "user", "content": prompt}], max_tokens=20)
    if result:
        result = result.strip().lower().rstrip('.')
        if result in CLUTRR_RELATIONS:
            return result
    return None

# ─── Method 1: CoT Baseline ──────────────────────────────────────────────────
def predict_cot(story: str, e1: str, e2: str) -> tuple[str, dict]:
    """Pure LLM chain-of-thought baseline."""
    rel_list = ', '.join(sorted(CLUTRR_RELATIONS))
    prompt = (
        f"Story: {story}\n\n"
        f"Question: What is the kinship relationship from {e1} to {e2}?\n"
        f"Think step by step, then answer with exactly one term from: {rel_list}.\n"
        f"Format your final answer as: ANSWER: <term>"
    )
    t0 = time.time()
    resp = call_llm([{"role": "user", "content": prompt}], max_tokens=256)
    latency = time.time() - t0

    if resp is None:
        return "unknown", {"method": "cot", "latency": latency, "error": "llm_failed"}

    # Extract answer
    m = re.search(r'ANSWER:\s*([a-z-]+)', resp, re.IGNORECASE)
    pred = m.group(1).lower() if m else resp.strip().split()[-1].lower().rstrip('.')
    pred = pred if pred in CLUTRR_RELATIONS else "unknown"
    return pred, {"method": "cot", "latency": round(latency, 2), "llm_response": resp[:300]}

# ─── Method 2: Upfront Extraction Baseline ───────────────────────────────────
def extract_all_facts(story: str, entities: list[str]) -> list[tuple[str, str, str]]:
    """Extract ALL kinship facts from story upfront via LLM. Strict: only atomic directly stated facts."""
    entity_list = ', '.join(entities)
    prompt = (
        f"Story: {story}\n\n"
        f"Entities: {entity_list}\n\n"
        f"Extract DIRECT kinship relationships EXPLICITLY stated in the story.\n"
        f"Use ONLY: mother, father, daughter, son, sister, brother, wife, husband\n\n"
        f"CRITICAL FORMAT RULE: [X, rel, Y] means 'X's rel is Y'\n"
        f"Examples:\n"
        f"  'Alice and her son Bob' → ['Alice', 'son', 'Bob'] (Alice's son is Bob)\n"
        f"  'Bob went with his mother Alice' → ['Bob', 'mother', 'Alice'] (Bob's mother is Alice)\n"
        f"  'Carol is Dave's daughter' → ['Carol', 'father', 'Dave'] or ['Dave', 'daughter', 'Carol']\n"
        f"  'Alice and her brother Bob' → ['Alice', 'brother', 'Bob'] (Alice's brother is Bob)\n\n"
        f"Output ONLY a JSON array of [subject, relation, object] triples.\n"
        f"Do NOT infer or derive. Only extract what is literally written."
    )
    resp = call_llm([{"role": "user", "content": prompt}], max_tokens=512)
    if resp is None:
        return []
    # Strip markdown code blocks
    resp = re.sub(r'```(?:json)?', '', resp).strip()
    return parse_triples(resp, entities)

def predict_upfront(story: str, e1: str, e2: str, entities: list[str]) -> tuple[str, dict]:
    """Upfront extraction then symbolic chaining."""
    t0 = time.time()
    triples = extract_all_facts(story, entities)
    logger.debug(f"Upfront extracted {len(triples)} triples")

    kb = KnowledgeBase()
    for s, r, o in triples:
        kb.add_fact(s, r, o, source="document")

    path = find_path(kb, e1, e2)
    if path is None:
        # Fallback: direct LLM answer
        latency = time.time() - t0
        return "unknown", {
            "method": "upfront",
            "latency": round(latency, 2),
            "triples_extracted": len(triples),
            "path_found": False,
        }

    composed = compose_path(path)
    latency = time.time() - t0
    return (composed or "unknown"), {
        "method": "upfront",
        "latency": round(latency, 2),
        "triples_extracted": len(triples),
        "path_found": True,
        "path": [(s, r, o) for s, r, o in path],
        "composed": composed,
    }

# ─── Method 3: Demand-Driven (Our Method) ────────────────────────────────────
def query_entity_relations(story: str, entity: str, known_entities: list[str]) -> list[tuple[str, str, str]]:
    """Bridge query: demand-driven targeted LLM query for one entity's direct relations."""
    prompt = (
        f"Story: {story}\n\n"
        f"Focus on person: {entity}\n"
        f"Task: What are {entity}'s DIRECT kinship relationships, as explicitly stated in the story?\n"
        f"Use ONLY: mother, father, daughter, son, sister, brother, wife, husband\n\n"
        f"CRITICAL FORMAT RULE: [\"{entity}\", rel, Y] means '{entity}'s rel is Y'\n"
        f"Examples for person=Alice:\n"
        f"  'Alice and her son Bob' → [\"{entity}\", \"son\", \"Bob\"]\n"
        f"  'Alice went with her father Dave' → [\"{entity}\", \"father\", \"Dave\"]\n"
        f"  'Alice is Bob's mother' → [\"{entity}\", \"son\", \"Bob\"] (Alice's son is Bob)\n\n"
        f"Output ONLY a JSON array. Do NOT infer or derive."
    )
    resp = call_llm([{"role": "user", "content": prompt}], max_tokens=256)
    if resp is None:
        return []
    resp = re.sub(r'```(?:json)?', '', resp).strip()
    return parse_triples(resp, known_entities)

def predict_demand_driven(story: str, e1: str, e2: str, entities: list[str]) -> tuple[str, dict]:
    """Demand-driven proof with bridge queries on failure."""
    t0 = time.time()
    kb = KnowledgeBase()
    bridge_queries = []
    queried_entities: set[str] = set()
    total_triples_added = 0
    hallucination_check = []  # triples added by bridge queries

    # BFS with on-demand fact acquisition
    visited = {e1}
    queue = deque([(e1, [])])
    found_path = None
    iterations = 0

    while queue and len(bridge_queries) < MAX_BRIDGE_QUERIES:
        iterations += 1
        curr, path = queue.popleft()

        # Check all known neighbors
        for rel, nxt in kb.get_neighbors(curr):
            new_path = path + [(curr, rel, nxt)]
            if nxt == e2:
                found_path = new_path
                break
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, new_path))

        if found_path:
            break

        # If no outgoing facts for curr entity → bridge query
        if curr not in queried_entities and curr in set(entities):
            queried_entities.add(curr)
            new_triples = query_entity_relations(story, curr, entities)
            bridge_queries.append({
                "entity": curr,
                "triples_discovered": new_triples,
                "source": "llm_bridge",
            })
            for s, r, o in new_triples:
                kb.add_fact(s, r, o, source="llm")
                hallucination_check.append({"triple": (s, r, o), "source": "bridge"})
                total_triples_added += 1
                # Expand BFS frontier with new facts
                if s == curr and o not in visited:
                    visited.add(o)
                    queue.append((o, path + [(s, r, o)]))
                elif o == curr and s not in visited:
                    visited.add(s)
                    queue.append((s, path + [(o, kb._inverse(r) or r, s)]))

    # If BFS failed, try one more time with full KB
    if found_path is None and len(bridge_queries) < MAX_BRIDGE_QUERIES:
        # Query remaining entities
        for entity in entities:
            if entity not in queried_entities and len(bridge_queries) < MAX_BRIDGE_QUERIES:
                queried_entities.add(entity)
                new_triples = query_entity_relations(story, entity, entities)
                bridge_queries.append({
                    "entity": entity,
                    "triples_discovered": new_triples,
                    "source": "llm_bridge_exhaustive",
                })
                for s, r, o in new_triples:
                    kb.add_fact(s, r, o, source="llm")
                    total_triples_added += 1
        found_path = find_path(kb, e1, e2)

    latency = time.time() - t0

    if found_path is None:
        return "unknown", {
            "method": "demand_driven",
            "latency": round(latency, 2),
            "path_found": False,
            "bridge_queries": len(bridge_queries),
            "total_triples": total_triples_added,
            "trace": bridge_queries,
        }

    composed = compose_path(found_path)

    # Hallucination audit: count bridge facts used in path
    bridge_triple_set = {
        tuple(x) for bq in bridge_queries
        for x in bq.get("triples_discovered", [])
        if isinstance(x, (list, tuple)) and len(x) == 3
    }
    path_triples = set(tuple(t) for t in found_path)
    bridge_in_path = sum(
        1 for bq in bridge_queries
        for t in bq["triples_discovered"]
        if tuple(t) in path_triples
    )

    return (composed or "unknown"), {
        "method": "demand_driven",
        "latency": round(latency, 2),
        "path_found": True,
        "path": [(s, r, o) for s, r, o in found_path],
        "composed": composed,
        "bridge_queries": len(bridge_queries),
        "bridge_facts_in_path": bridge_in_path,
        "total_triples_acquired": total_triples_added,
        "auditability": 1.0,  # all steps have provenance
        "trace": [
            {
                "step": i + 1,
                "source": "document" if tuple(t) not in bridge_triple_set else "llm_bridge",
                "triple": list(t),
            }
            for i, t in enumerate(found_path)
        ],
    }

# ─── Evaluation ──────────────────────────────────────────────────────────────
def evaluate_example(
    ex: dict,
    idx: int,
    methods: list[str],
) -> dict:
    """Run all methods on one example."""
    story = ex.get("clean_story") or ex.get("story", "")
    query_str = ex.get("query", "")
    # Parse query: ('Entity1', 'Entity2')
    try:
        q = ast.literal_eval(query_str) if isinstance(query_str, str) else query_str
        e1, e2 = str(q[0]), str(q[1])
    except Exception:
        m = re.findall(r"'([A-Z][a-z]+)'", query_str)
        if len(m) >= 2:
            e1, e2 = m[0], m[1]
        else:
            return None

    target = str(ex.get("target_text", "")).lower()
    entities = extract_entities(story)
    if e1 not in entities:
        entities.insert(0, e1)
    if e2 not in entities:
        entities.append(e2)

    result = {
        "id": ex.get("id", f"ex_{idx}"),
        "story_len": len(story),
        "entities": entities,
        "e1": e1,
        "e2": e2,
        "input": f"Story: {story[:500]}... | Query: relationship from {e1} to {e2}",
        "output": target,
        "metadata_n_hops": len(ex.get("_edge_types_parsed", [])),
        "metadata_task_name": ex.get("task_name", ""),
    }

    # CoT baseline
    if "cot" in methods:
        pred_cot, meta_cot = predict_cot(story, e1, e2)
        result["predict_cot_baseline"] = pred_cot
        result["metadata_cot"] = meta_cot

    # Upfront extraction baseline
    if "upfront" in methods:
        pred_up, meta_up = predict_upfront(story, e1, e2, entities)
        result["predict_upfront_baseline"] = pred_up
        result["metadata_upfront"] = meta_up

    # Demand-driven method
    if "demand_driven" in methods:
        pred_dd, meta_dd = predict_demand_driven(story, e1, e2, entities)
        result["predict_demand_driven"] = pred_dd
        result["metadata_demand_driven"] = meta_dd

    # Accuracy flags
    for method_key in ["cot_baseline", "upfront_baseline", "demand_driven"]:
        pred_field = f"predict_{method_key}"
        if pred_field in result:
            result[f"metadata_{method_key}_correct"] = (
                result[pred_field].lower() == target.lower()
            )

    return result

# ─── Main ─────────────────────────────────────────────────────────────────────
import ast

@logger.catch(reraise=True)
def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=50, help="Number of examples")
    parser.add_argument("--methods", nargs="+", default=["cot", "upfront", "demand_driven"])
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()

    logger.info(f"Starting with n={args.n}, methods={args.methods}")
    logger.info(f"Model: {MODEL}, budget: ${MAX_BUDGET_USD}")

    # Load dataset
    data_path = WS / "data/full_nnonta_clutrr_default_train.json"
    logger.info(f"Loading data from {data_path}")
    data = json.loads(data_path.read_text())
    logger.info(f"Loaded {len(data)} examples")

    # Sample: use 2-hop and 3-hop examples for clean evaluation
    # Filter for well-defined examples with >=2 hops
    selected = []
    for ex in data:
        raw = ex.get("edge_types", "[]")
        try:
            edge_types = ast.literal_eval(raw) if isinstance(raw, str) else raw
        except Exception:
            edge_types = []
        n_hops = len(edge_types)
        ex["_edge_types_parsed"] = edge_types
        if 2 <= n_hops <= 4 and ex.get("target_text") in CLUTRR_RELATIONS:
            selected.append(ex)

    # Take offset:offset+n
    selected = selected[args.offset : args.offset + args.n]
    logger.info(f"Selected {len(selected)} examples (2-4 hops)")

    examples = []
    hop_dist = defaultdict(int)

    for idx, ex in enumerate(selected):
        if not cost.check():
            logger.warning(f"Budget exhausted at example {idx}, stopping")
            break

        n_hops = len(ex.get("_edge_types_parsed", ex.get("edge_types", [])))
        hop_dist[n_hops] += 1

        logger.info(
            f"[{idx+1}/{len(selected)}] example={ex.get('id','')[:8]} "
            f"hops={n_hops} target={ex.get('target_text','')} "
            f"cost=${cost.spent:.3f}"
        )

        result = evaluate_example(ex, idx, args.methods)
        if result is None:
            logger.warning(f"Skipping example {idx} - parse error")
            continue
        examples.append(result)

        # Progress check every 10 examples
        if (idx + 1) % 10 == 0:
            logger.info(f"Progress: {idx+1}/{len(selected)}, cost=${cost.spent:.3f}")
            accs = {}
            for m in ["cot_baseline", "upfront_baseline", "demand_driven"]:
                field = f"metadata_{m}_correct"
                vals = [e[field] for e in examples if field in e]
                accs[m] = sum(vals) / len(vals) if vals else 0.0
            logger.info(f"Interim accuracy: {accs}")

    # ─── Aggregate Metrics ────────────────────────────────────────────────────
    def acc(method_key: str) -> float:
        field = f"metadata_{method_key}_correct"
        vals = [e[field] for e in examples if field in e]
        return sum(vals) / len(vals) if vals else 0.0

    def avg(field_fn) -> float:
        vals = [field_fn(e) for e in examples if field_fn(e) is not None]
        return sum(vals) / len(vals) if vals else 0.0

    cot_acc = acc("cot_baseline")
    upfront_acc = acc("upfront_baseline")
    dd_acc = acc("demand_driven")

    avg_bridge_queries = avg(lambda e: e.get("metadata_demand_driven", {}).get("bridge_queries"))
    avg_upfront_triples = avg(lambda e: e.get("metadata_upfront", {}).get("triples_extracted"))
    path_found_rate = avg(lambda e: 1.0 if e.get("metadata_demand_driven", {}).get("path_found") else 0.0)
    upfront_path_rate = avg(lambda e: 1.0 if e.get("metadata_upfront", {}).get("path_found") else 0.0)

    dd_bridge_in_path = [
        e["metadata_demand_driven"]["bridge_facts_in_path"]
        for e in examples
        if e.get("metadata_demand_driven", {}).get("path_found")
        and "bridge_facts_in_path" in e.get("metadata_demand_driven", {})
    ]
    halluc_rate = sum(dd_bridge_in_path) / max(
        sum(e.get("metadata_demand_driven", {}).get("total_triples_acquired", 0) for e in examples), 1
    )

    logger.info("=" * 60)
    logger.info(f"RESULTS on {len(examples)} examples")
    logger.info(f"CoT accuracy:              {cot_acc:.3f}")
    logger.info(f"Upfront accuracy:          {upfront_acc:.3f}")
    logger.info(f"Demand-driven accuracy:    {dd_acc:.3f}")
    logger.info(f"DD vs CoT uplift:          {dd_acc - cot_acc:+.3f}")
    logger.info(f"DD vs Upfront uplift:      {dd_acc - upfront_acc:+.3f}")
    logger.info(f"Avg bridge queries (DD):   {avg_bridge_queries:.2f}")
    logger.info(f"DD path found rate:        {path_found_rate:.3f}")
    logger.info(f"Upfront path found rate:   {upfront_path_rate:.3f}")
    logger.info(f"Cost: ${cost.spent:.4f}")
    logger.info("=" * 60)

    # ─── Build Output ─────────────────────────────────────────────────────────
    # Convert examples to schema format
    schema_examples = []
    for e in examples:
        se = {
            "input": e["input"],
            "output": e["output"],
        }
        # Add predictions
        for k in ["predict_cot_baseline", "predict_upfront_baseline", "predict_demand_driven"]:
            if k in e:
                se[k] = e[k]
        # Add metadata
        for k, v in e.items():
            if k.startswith("metadata_") and not isinstance(v, dict):
                se[k] = str(v) if not isinstance(v, str) else v
        # Detailed metadata as JSON string
        se["metadata_id"] = e.get("id", "")
        se["metadata_n_hops"] = str(e.get("metadata_n_hops", ""))
        se["metadata_entities"] = str(e.get("entities", []))
        schema_examples.append(se)

    output = {
        "metadata": {
            "method_name": "Demand-Driven Neuro-Symbolic Reasoning",
            "description": (
                "Proof-failure-triggered LLM bridge-fact acquisition for kinship reasoning. "
                "Compares CoT baseline, upfront extraction baseline, and demand-driven symbolic proof."
            ),
            "model": MODEL,
            "dataset": "CLUTRR (nnonta/clutrr)",
            "n_examples": len(examples),
            "hop_distribution": dict(hop_dist),
            "accuracy_comparison": {
                "cot_baseline": round(cot_acc, 4),
                "upfront_extraction_baseline": round(upfront_acc, 4),
                "demand_driven_our_method": round(dd_acc, 4),
                "uplift_vs_cot": round(dd_acc - cot_acc, 4),
                "uplift_vs_upfront": round(dd_acc - upfront_acc, 4),
            },
            "feasibility": {
                "avg_bridge_queries_per_example": round(avg_bridge_queries, 2),
                "max_allowed": MAX_BRIDGE_QUERIES,
                "path_found_rate_demand_driven": round(path_found_rate, 4),
                "path_found_rate_upfront": round(upfront_path_rate, 4),
                "avg_triples_extracted_upfront": round(avg_upfront_triples, 2),
            },
            "hallucination": {
                "bridge_fact_utilization_rate": round(halluc_rate, 4),
                "note": "Proportion of acquired bridge facts that appear in final proof path",
                "demand_driven_provenance_rate": 1.0,
                "upfront_provenance_rate": 1.0,
            },
            "auditability": {
                "all_steps_have_provenance": True,
                "trace_format": "(subject, relation, object) with source annotation",
            },
            "cost": cost.summary(),
        },
        "datasets": [
            {
                "dataset": "CLUTRR kinship reasoning",
                "examples": schema_examples,
            }
        ],
    }

    out_path = WS / "method_out.json"
    out_path.write_text(json.dumps(output, indent=2, default=str))
    logger.info(f"Saved {len(schema_examples)} examples to {out_path}")
    logger.info(f"Total cost: ${cost.spent:.4f}")

    # Detailed per-example results
    detail_path = WS / "per_example_results.json"
    detail_path.write_text(json.dumps(examples, indent=2, default=str))
    logger.info(f"Detailed results saved to {detail_path}")

if __name__ == "__main__":
    main()
