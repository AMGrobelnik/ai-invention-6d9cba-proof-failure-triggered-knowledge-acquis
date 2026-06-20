#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["loguru"]
# ///
"""
Load FOLIO and RuleTaker datasets and normalize to exp_sel_data_out schema.
Selected datasets:
  1. FOLIO - expert FOL annotations (premises-FOL, conclusion-FOL) for evaluating FOL translation
  2. RuleTaker - canonical rule-based deduction benchmark (707k rows, 8 depth variants)
"""

import json
import re
import sys
from pathlib import Path

from loguru import logger

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
Path("logs").mkdir(exist_ok=True)
logger.add("logs/data.log", rotation="30 MB", level="DEBUG")

WS = Path("/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1")
TMP = WS / "temp" / "datasets"

MAX_RULETAKER = 50000   # cap to avoid 415MB blowout; stratified by depth


def load_folio() -> list[dict]:
    """Load FOLIO: natural language → FOL, with gold FOL annotations."""
    path = TMP / "full_folio.json"
    if not path.exists():
        logger.warning(f"FOLIO not found at {path}")
        return []
    rows = json.loads(path.read_text())
    logger.info(f"FOLIO: {len(rows)} rows loaded")
    examples = []
    for row in rows:
        premises = row.get("premises", "").strip()
        premises_fol = row.get("premises-FOL", "").strip()
        conclusion = row.get("conclusion", "").strip()
        conclusion_fol = row.get("conclusion-FOL", "").strip()
        label = str(row.get("label", ""))
        split = row.get("_split", "train")
        story_id = str(row.get("story_id", ""))
        example_id = str(row.get("example_id", ""))

        # Count atomic premises
        atomic_facts = [p.strip() for p in premises.split("\n") if p.strip()]
        fol_steps = [f.strip() for f in premises_fol.split("\n") if f.strip()]

        # input = premises as document + conclusion as query
        input_text = f"Document: {premises}\n\nQuery: Is the following true? {conclusion}"
        output_text = label

        examples.append({
            "input": input_text,
            "output": output_text,
            "metadata_source_dataset": "folio",
            "metadata_reasoning_type": "first_order_logic",
            "metadata_split": split,
            "metadata_story_id": story_id,
            "metadata_example_id": example_id,
            "metadata_n_atomic_facts": len(atomic_facts),
            "metadata_n_fol_steps": len(fol_steps),
            "metadata_multi_hop_depth": len(fol_steps),
            "metadata_premises_fol": premises_fol[:500] if premises_fol else "",
            "metadata_conclusion_fol": conclusion_fol[:200] if conclusion_fol else "",
            "metadata_conclusion": conclusion,
            "metadata_task_type": "logical_entailment",
        })
    logger.info(f"FOLIO: {len(examples)} examples prepared")
    return examples


def load_ruletaker(max_rows: int = MAX_RULETAKER) -> list[dict]:
    """Load RuleTaker: rule-based deduction, depth 0-5+."""
    path = TMP / "full_ruletaker.json"
    if not path.exists():
        logger.warning(f"RuleTaker not found at {path}")
        return []

    logger.info(f"Loading RuleTaker (up to {max_rows} rows)...")
    raw_rows = json.loads(path.read_text())
    logger.info(f"RuleTaker: {len(raw_rows)} raw rows")

    # Sample evenly across depth configs
    from collections import defaultdict
    import random
    rng = random.Random(42)

    by_depth: dict[str, list] = defaultdict(list)
    for row in raw_rows:
        cfg = row.get("config", "depth-0")
        by_depth[cfg].append(row)

    depths = sorted(by_depth.keys())
    logger.info(f"RuleTaker depth distribution: { {d: len(v) for d, v in by_depth.items()} }")

    per_depth = max(1, max_rows // len(depths)) if depths else max_rows
    sampled = []
    for depth in depths:
        pool = by_depth[depth]
        take = min(per_depth, len(pool))
        sampled.extend(rng.sample(pool, take))
    sampled = sampled[:max_rows]
    logger.info(f"RuleTaker: {len(sampled)} rows after sampling")

    examples = []
    for row in sampled:
        context = row.get("context", "").strip()
        question = row.get("question", "").strip()
        label = str(row.get("label", ""))
        config = row.get("config", "")
        split = row.get("_split", "train")

        # Extract facts vs rules from context
        sentences = [s.strip() for s in context.replace(". ", ".|").split("|") if s.strip()]
        facts = [s for s in sentences if not s.lower().startswith("if ")]
        rules = [s for s in sentences if s.lower().startswith("if ")]

        depth_match = re.search(r"depth-(\d+)", config or "")
        depth = int(depth_match.group(1)) if depth_match else 0

        input_text = f"Context: {context}\n\nQuery: {question}"

        examples.append({
            "input": input_text,
            "output": label,
            "metadata_source_dataset": "ruletaker",
            "metadata_reasoning_type": "rule_based_deduction",
            "metadata_split": split,
            "metadata_config": config,
            "metadata_multi_hop_depth": depth,
            "metadata_n_facts": len(facts),
            "metadata_n_rules": len(rules),
            "metadata_task_type": "logical_entailment",
        })
    logger.info(f"RuleTaker: {len(examples)} examples prepared")
    return examples


@logger.catch(reraise=True)
def main():
    folio_examples = load_folio()
    ruletaker_examples = load_ruletaker()

    datasets = []
    if folio_examples:
        datasets.append({"dataset": "folio", "examples": folio_examples})
    if ruletaker_examples:
        datasets.append({"dataset": "ruletaker", "examples": ruletaker_examples})

    output = {"datasets": datasets}
    total = sum(len(d["examples"]) for d in datasets)
    logger.info(f"Total examples: {total} across {len(datasets)} datasets")

    out_path = WS / "full_data_out.json"
    out_path.write_text(json.dumps(output, indent=2, ensure_ascii=False))
    logger.info(f"Saved full_data_out.json ({out_path.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
