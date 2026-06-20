#!/usr/bin/env python3
"""Post-hoc analysis: extraction precision/recall + hallucination audit."""
import json
import ast
import re
from pathlib import Path
from collections import Counter, defaultdict
from loguru import logger
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")

WS = Path(__file__).parent

def extract_gold_facts(example: dict) -> set[tuple[str, str, str]]:
    """Extract gold atomic facts from proof_state."""
    proof_raw = example.get("proof_state", "[]")
    try:
        proof = ast.literal_eval(proof_raw) if isinstance(proof_raw, str) else proof_raw
    except Exception:
        return set()
    gold = set()
    if isinstance(proof, list):
        for p in proof:
            if isinstance(p, dict):
                for k, v in p.items():
                    for triple in v:
                        if len(triple) == 3:
                            gold.add(tuple(triple))
    return gold


def normalize(triples: list) -> set[tuple[str, str, str]]:
    """Normalize extracted triples."""
    result = set()
    for t in (triples or []):
        if isinstance(t, (list, tuple)) and len(t) == 3:
            result.add((str(t[0]), str(t[1]).lower(), str(t[2])))
    return result


def compute_extraction_metrics(gold: set, predicted: set) -> dict:
    """Compute precision, recall, F1 for fact extraction."""
    if not gold and not predicted:
        return {"precision": 1.0, "recall": 1.0, "f1": 1.0, "tp": 0, "fp": 0, "fn": 0}
    tp = len(gold & predicted)
    fp = len(predicted - gold)
    fn = len(gold - predicted)
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
    return {"precision": round(prec, 4), "recall": round(rec, 4), "f1": round(f1, 4),
            "tp": tp, "fp": fp, "fn": fn}


def main():
    # Load dataset for gold facts
    data_path = WS / "data/full_nnonta_clutrr_default_train.json"
    raw_data = json.loads(data_path.read_text())
    data_by_id = {d["id"]: d for d in raw_data}

    # Load per-example results
    results_path = WS / "per_example_results.json"
    if not results_path.exists():
        logger.error("per_example_results.json not found")
        return
    results = json.loads(results_path.read_text())
    logger.info(f"Loaded {len(results)} results")

    # Compute extraction precision/recall for upfront and demand-driven
    upfront_metrics = []
    dd_metrics = []
    hop_accuracy = defaultdict(lambda: {"cot": [], "upfront": [], "dd": []})

    for r in results:
        ex_id = r.get("id", "")
        raw = data_by_id.get(ex_id, {})
        gold = extract_gold_facts(raw)

        n_hops = int(r.get("metadata_n_hops", 2))

        # Upfront extraction
        up_meta = r.get("metadata_upfront", {})
        up_path = up_meta.get("path", [])
        up_extracted = normalize(up_path)
        if gold:
            upfront_metrics.append(compute_extraction_metrics(gold, up_extracted))

        # Demand-driven - facts in path
        dd_meta = r.get("metadata_demand_driven", {})
        dd_path = dd_meta.get("path", [])
        dd_extracted = normalize(dd_path)
        if gold:
            dd_metrics.append(compute_extraction_metrics(gold, dd_extracted))

        # Accuracy by hop
        hop_accuracy[n_hops]["cot"].append(
            1 if r.get("predict_cot_baseline", "") == r.get("output", "") else 0)
        hop_accuracy[n_hops]["upfront"].append(
            1 if r.get("predict_upfront_baseline", "") == r.get("output", "") else 0)
        hop_accuracy[n_hops]["dd"].append(
            1 if r.get("predict_demand_driven", "") == r.get("output", "") else 0)

    def avg(lst, key):
        vals = [d[key] for d in lst if d]
        return round(sum(vals) / len(vals), 4) if vals else 0.0

    logger.info("=== EXTRACTION METRICS ===")
    logger.info(f"Upfront - Precision: {avg(upfront_metrics, 'precision'):.3f}, "
                f"Recall: {avg(upfront_metrics, 'recall'):.3f}, "
                f"F1: {avg(upfront_metrics, 'f1'):.3f}")
    logger.info(f"Demand-Driven - Precision: {avg(dd_metrics, 'precision'):.3f}, "
                f"Recall: {avg(dd_metrics, 'recall'):.3f}, "
                f"F1: {avg(dd_metrics, 'f1'):.3f}")

    logger.info("=== ACCURACY BY HOP COUNT ===")
    for hop in sorted(hop_accuracy.keys()):
        d = hop_accuracy[hop]
        n = len(d["cot"])
        cot_a = sum(d["cot"]) / n if n else 0
        up_a = sum(d["upfront"]) / n if n else 0
        dd_a = sum(d["dd"]) / n if n else 0
        logger.info(f"  {hop}-hop (n={n}): CoT={cot_a:.3f} Upfront={up_a:.3f} DD={dd_a:.3f}")

    # Relation confusion matrix
    logger.info("=== RELATION ERRORS (DD) ===")
    errors = Counter()
    for r in results:
        pred = r.get("predict_demand_driven", "")
        target = r.get("output", "")
        if pred != target:
            errors[(target, pred)] += 1
    for (t, p), c in errors.most_common(10):
        logger.info(f"  True={t} Pred={p}: {c}")

    # Hallucination analysis: bridge facts NOT in gold
    bridge_halluc = []
    for r in results:
        dd_meta = r.get("metadata_demand_driven", {})
        trace = dd_meta.get("trace", [])
        ex_id = r.get("id", "")
        raw = data_by_id.get(ex_id, {})
        gold = extract_gold_facts(raw)
        bridge_steps = [t for t in trace if t.get("source") == "llm_bridge"]
        for step in bridge_steps:
            triple = tuple(step.get("triple", []))
            if len(triple) == 3:
                in_gold = triple in gold
                bridge_halluc.append({"triple": triple, "in_gold": in_gold})

    if bridge_halluc:
        halluc_rate = sum(1 for b in bridge_halluc if not b["in_gold"]) / len(bridge_halluc)
        logger.info(f"=== HALLUCINATION RATE ===")
        logger.info(f"  Bridge facts: {len(bridge_halluc)}")
        logger.info(f"  Not in gold: {sum(1 for b in bridge_halluc if not b['in_gold'])}")
        logger.info(f"  Hallucination rate: {halluc_rate:.3f}")

    # Summary dict for enriching method_out.json
    analysis = {
        "extraction_precision_recall": {
            "upfront": {k: avg(upfront_metrics, k) for k in ["precision", "recall", "f1"]},
            "demand_driven": {k: avg(dd_metrics, k) for k in ["precision", "recall", "f1"]},
        },
        "accuracy_by_hop": {
            str(hop): {
                "n": len(d["cot"]),
                "cot": round(sum(d["cot"]) / len(d["cot"]), 4) if d["cot"] else 0,
                "upfront": round(sum(d["upfront"]) / len(d["upfront"]), 4) if d["upfront"] else 0,
                "demand_driven": round(sum(d["dd"]) / len(d["dd"]), 4) if d["dd"] else 0,
            }
            for hop, d in hop_accuracy.items()
        },
        "hallucination": {
            "bridge_facts_total": len(bridge_halluc),
            "bridge_facts_not_in_gold": sum(1 for b in bridge_halluc if not b["in_gold"]),
            "hallucination_rate": round(halluc_rate if bridge_halluc else 0.0, 4),
        } if bridge_halluc else {},
    }

    # Update method_out.json with analysis
    method_out_path = WS / "method_out.json"
    if method_out_path.exists():
        method_out = json.loads(method_out_path.read_text())
        method_out["metadata"]["analysis"] = analysis
        method_out_path.write_text(json.dumps(method_out, indent=2))
        logger.info("Updated method_out.json with analysis")

    return analysis


if __name__ == "__main__":
    main()
