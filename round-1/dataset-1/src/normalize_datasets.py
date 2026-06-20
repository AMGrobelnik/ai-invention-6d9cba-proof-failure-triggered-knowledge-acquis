#!/usr/bin/env python3
"""Normalize downloaded datasets to unified JSON schema and generate output files."""

import json
import sys
import re
import hashlib
from pathlib import Path
from loguru import logger
import random

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/normalize.log", rotation="30 MB", level="DEBUG")

Path("logs").mkdir(exist_ok=True)

OUT_DIR = Path("temp/datasets")

# Unified schema fields:
# document_text, query, ground_atomic_facts, gold_proof_chain,
# expected_answer, multi_hop_depth, data_split, source_dataset, reasoning_type


def normalize_folio(rows: list) -> list:
    """Normalize FOLIO dataset rows."""
    out = []
    for row in rows:
        premises = row.get("premises", "")
        premises_fol = row.get("premises-FOL", "")
        conclusion = row.get("conclusion", "")
        conclusion_fol = row.get("conclusion-FOL", "")
        label = row.get("label", "")
        split = row.get("_split", "train")

        # Extract atomic facts from premises (each line is a fact)
        atomic_facts = [p.strip() for p in premises.split("\n") if p.strip()]
        fol_facts = [p.strip() for p in premises_fol.split("\n") if p.strip()]

        out.append({
            "document_text": premises,
            "query": f"Is the following true? {conclusion}",
            "ground_atomic_facts": atomic_facts,
            "gold_proof_chain": fol_facts,  # FOL formulas as proof steps
            "expected_answer": label,  # True/False/Unknown
            "multi_hop_depth": len(atomic_facts),  # proxy for complexity
            "data_split": split,
            "source_dataset": "folio",
            "reasoning_type": "first_order_logic",
            "meta": {
                "story_id": row.get("story_id", ""),
                "conclusion_fol": conclusion_fol,
                "example_id": row.get("example_id", ""),
            }
        })
    return out


def normalize_ruletaker(rows: list) -> list:
    """Normalize RuleTaker dataset rows."""
    out = []
    for row in rows:
        context = row.get("context", "")
        question = row.get("question", "")
        label = row.get("label", "")
        config = row.get("config", "")
        split = row.get("_split", "train")

        # Extract facts (sentences ending with period before rules)
        sentences = [s.strip() for s in context.split(".") if s.strip()]
        facts = [s for s in sentences if not s.lower().startswith("if ")]
        rules = [s for s in sentences if s.lower().startswith("if ")]

        # Depth from config field (depth-0 through depth-5+)
        depth_match = re.search(r"depth-(\d+)", config or "")
        depth = int(depth_match.group(1)) if depth_match else 1

        out.append({
            "document_text": context,
            "query": question,
            "ground_atomic_facts": facts,
            "gold_proof_chain": rules,  # rules as proof steps
            "expected_answer": label,
            "multi_hop_depth": depth,
            "data_split": split,
            "source_dataset": "ruletaker",
            "reasoning_type": "rule_based",
            "meta": {"config": config}
        })
    return out


def normalize_proofwriter(rows: list) -> list:
    """Normalize ProofWriter dataset rows."""
    out = []
    for row in rows:
        theory = row.get("theory", "")
        question = row.get("question", "")
        answer = row.get("answer", "")
        qdep = row.get("QDep", 0)
        all_proofs = row.get("allProofs", "")
        config = row.get("config", "")
        split = row.get("_split", "train")

        # Extract facts and rules from theory
        sentences = [s.strip() for s in theory.split(".") if s.strip()]
        facts = [s for s in sentences if not s.lower().startswith("if ")]
        rules = [s for s in sentences if s.lower().startswith("if ")]

        # Parse proof chain from allProofs
        proof_chain = []
        if all_proofs:
            # Format: "@depth: fact1.[(ref)] fact2.[(ref)]"
            steps = re.findall(r"@\d+: (.+?)(?=@\d+:|$)", all_proofs)
            proof_chain = [s.strip() for s in steps if s.strip()]

        out.append({
            "document_text": theory,
            "query": question,
            "ground_atomic_facts": facts,
            "gold_proof_chain": proof_chain,
            "expected_answer": str(answer),
            "multi_hop_depth": int(qdep) if qdep is not None else 0,
            "data_split": split,
            "source_dataset": "proofwriter",
            "reasoning_type": "rule_based",
            "meta": {
                "config": config,
                "NFact": row.get("NFact", 0),
                "NRule": row.get("NRule", 0),
                "maxD": row.get("maxD", 0),
            }
        })
    return out


def normalize_entailment_bank(rows: list) -> list:
    """Normalize EntailmentBank dataset rows."""
    out = []
    for row in rows:
        context = row.get("context", "")
        question = row.get("question", "")
        answer = row.get("answer", "")
        proof = row.get("proof", "")
        depth = row.get("depth_of_proof", 0)
        split = row.get("_split", "train")

        # Extract sentences from context (sent1: ..., sent2: ...)
        sent_matches = re.findall(r"sent\d+:\s*(.+?)(?=sent\d+:|$)", context)
        facts = [s.strip() for s in sent_matches if s.strip()]
        if not facts:
            facts = [s.strip() for s in context.split(". ") if s.strip()]

        # Parse proof steps
        proof_steps = []
        if proof:
            proof_steps = [s.strip() for s in proof.split(";") if s.strip()]

        out.append({
            "document_text": context,
            "query": question,
            "ground_atomic_facts": facts,
            "gold_proof_chain": proof_steps,
            "expected_answer": str(answer),
            "multi_hop_depth": int(depth) if depth else 1,
            "data_split": split,
            "source_dataset": "entailment_bank",
            "reasoning_type": "multi_hop_inference",
            "meta": {
                "id": row.get("id", ""),
                "length_of_proof": row.get("length_of_proof", 0),
            }
        })
    return out


@logger.catch(reraise=True)
def main():
    normalizers = {
        "folio": (OUT_DIR / "full_folio.json", normalize_folio),
        "ruletaker": (OUT_DIR / "full_ruletaker.json", normalize_ruletaker),
        "proofwriter": (OUT_DIR / "full_proofwriter.json", normalize_proofwriter),
        "entailment_bank": (OUT_DIR / "full_entailment_bank.json", normalize_entailment_bank),
    }

    all_rows = []
    stats = {}

    for name, (path, normalizer) in normalizers.items():
        if not path.exists():
            # Try to load proofwriter validation as fallback
            alt_path = OUT_DIR / f"full_tasksource_{name}_default_validation.json"
            if alt_path.exists():
                path = alt_path
            else:
                logger.warning(f"Dataset {name} not found at {path}")
                continue

        logger.info(f"Loading {name} from {path} ({path.stat().st_size / 1e6:.1f} MB)")
        data = json.loads(path.read_text())
        if not data:
            logger.warning(f"Empty data for {name}")
            continue

        normalized = normalizer(data)
        logger.info(f"{name}: {len(normalized)} rows normalized")

        depths = [r["multi_hop_depth"] for r in normalized]
        splits = {}
        for r in normalized:
            splits[r["data_split"]] = splits.get(r["data_split"], 0) + 1

        stats[name] = {
            "total_rows": len(normalized),
            "splits": splits,
            "avg_depth": sum(depths) / len(depths) if depths else 0,
            "max_depth": max(depths) if depths else 0,
            "avg_doc_len": sum(len(r["document_text"]) for r in normalized) / len(normalized),
            "avg_facts": sum(len(r["ground_atomic_facts"]) for r in normalized) / len(normalized),
            "avg_proof_chain": sum(len(r["gold_proof_chain"]) for r in normalized) / len(normalized),
        }
        all_rows.extend(normalized)

    logger.info(f"Total combined rows: {len(all_rows)}")

    if not all_rows:
        logger.error("No rows collected. Check dataset downloads.")
        sys.exit(1)

    # Generate mini (100 rows, stratified)
    rng = random.Random(42)
    sources = list(set(r["source_dataset"] for r in all_rows))
    mini_rows = []
    per_source = max(1, 100 // len(sources))
    for src in sources:
        src_rows = [r for r in all_rows if r["source_dataset"] == src]
        mini_rows.extend(rng.sample(src_rows, min(per_source, len(src_rows))))
    mini_rows = mini_rows[:100]
    logger.info(f"Mini split: {len(mini_rows)} rows")

    # Generate preview (1000 rows, stratified)
    preview_rows = []
    per_source_prev = max(1, 1000 // len(sources))
    for src in sources:
        src_rows = [r for r in all_rows if r["source_dataset"] == src]
        preview_rows.extend(rng.sample(src_rows, min(per_source_prev, len(src_rows))))
    preview_rows = preview_rows[:1000]
    logger.info(f"Preview split: {len(preview_rows)} rows")

    # Save outputs
    ws = Path("/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1")

    (ws / "mini_split.json").write_text(json.dumps(mini_rows, indent=2))
    (ws / "preview_split.json").write_text(json.dumps(preview_rows, indent=2))

    # Save full (data_out.json) - may be large
    data_out = ws / "data_out.json"
    data_out.write_text(json.dumps(all_rows, indent=2))
    logger.info(f"data_out.json: {data_out.stat().st_size / 1e6:.1f} MB")

    # Dataset statistics
    (ws / "dataset_statistics.json").write_text(json.dumps({
        "total_rows": len(all_rows),
        "sources": sources,
        "per_dataset": stats,
        "mini_rows": len(mini_rows),
        "preview_rows": len(preview_rows),
    }, indent=2))

    logger.info("Normalization complete.")


if __name__ == "__main__":
    main()
