#!/usr/bin/env python3
"""Download FOLIO, RuleTaker, ProofWriter, EntailmentBank datasets and normalize to unified schema."""

import json
import sys
from pathlib import Path
from loguru import logger

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

Path("logs").mkdir(exist_ok=True)
Path("temp/datasets").mkdir(parents=True, exist_ok=True)

OUT_DIR = Path("temp/datasets")


def download_folio():
    from datasets import load_dataset
    logger.info("Downloading tasksource/folio...")
    ds = load_dataset("tasksource/folio", trust_remote_code=True)
    rows = []
    for split_name, split in ds.items():
        for row in split:
            rows.append({**row, "_split": split_name})
    logger.info(f"FOLIO: {len(rows)} rows across splits: {list(ds.keys())}")
    out = OUT_DIR / "full_folio.json"
    out.write_text(json.dumps(rows, indent=2))
    logger.info(f"Saved FOLIO to {out}")
    return rows


def download_ruletaker():
    from datasets import load_dataset
    logger.info("Downloading tasksource/ruletaker...")
    ds = load_dataset("tasksource/ruletaker", trust_remote_code=True)
    rows = []
    for split_name, split in ds.items():
        for row in split:
            rows.append({**row, "_split": split_name})
    logger.info(f"RuleTaker: {len(rows)} rows across splits: {list(ds.keys())}")
    out = OUT_DIR / "full_ruletaker.json"
    out.write_text(json.dumps(rows, indent=2))
    logger.info(f"Saved RuleTaker to {out}")
    return rows


def download_proofwriter():
    from datasets import load_dataset
    logger.info("Downloading tasksource/proofwriter...")
    ds = load_dataset("tasksource/proofwriter", trust_remote_code=True)
    rows = []
    for split_name, split in ds.items():
        for row in split:
            rows.append({**row, "_split": split_name})
    logger.info(f"ProofWriter: {len(rows)} rows across splits: {list(ds.keys())}")
    out = OUT_DIR / "full_proofwriter.json"
    out.write_text(json.dumps(rows, indent=2))
    logger.info(f"Saved ProofWriter to {out}")
    return rows


def download_entailment_bank():
    from datasets import load_dataset
    logger.info("Downloading allenai/entailment_bank...")
    try:
        ds = load_dataset("allenai/entailment_bank", trust_remote_code=True)
    except Exception as e:
        logger.warning(f"allenai/entailment_bank failed: {e}, trying ariesutiono/entailment-bank-v3")
        ds = load_dataset("ariesutiono/entailment-bank-v3", trust_remote_code=True)
    rows = []
    for split_name, split in ds.items():
        for row in split:
            rows.append({**row, "_split": split_name})
    logger.info(f"EntailmentBank: {len(rows)} rows across splits: {list(ds.keys())}")
    out = OUT_DIR / "full_entailment_bank.json"
    out.write_text(json.dumps(rows, indent=2))
    logger.info(f"Saved EntailmentBank to {out}")
    return rows


@logger.catch(reraise=True)
def main():
    results = {}

    for name, fn in [
        ("folio", download_folio),
        ("ruletaker", download_ruletaker),
        ("proofwriter", download_proofwriter),
        ("entailment_bank", download_entailment_bank),
    ]:
        try:
            rows = fn()
            results[name] = len(rows)
        except Exception as e:
            logger.error(f"Failed to download {name}: {e}")
            results[name] = 0

    logger.info(f"Download summary: {results}")
    (OUT_DIR / "download_summary.json").write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
