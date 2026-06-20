#!/usr/bin/env python3
"""Fetch FOLIO and RuleTaker using datasets library, save to temp/datasets/."""

import json
import sys
from pathlib import Path
from loguru import logger

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
Path("logs").mkdir(exist_ok=True)
logger.add("logs/fetch.log", rotation="30 MB", level="DEBUG")

OUT = Path("temp/datasets")


def save(name: str, rows: list):
    p = OUT / f"full_{name}.json"
    p.write_text(json.dumps(rows, indent=2))
    logger.info(f"Saved {len(rows)} rows to {p} ({p.stat().st_size/1e6:.1f}MB)")


@logger.catch(reraise=True)
def main():
    from datasets import load_dataset

    # FOLIO
    try:
        logger.info("Loading tasksource/folio...")
        ds = load_dataset("tasksource/folio")
        rows = []
        for split, data in ds.items():
            for r in data:
                rows.append({**dict(r), "_split": split})
        save("folio", rows)
    except Exception as e:
        logger.error(f"FOLIO failed: {e}")

    # RuleTaker
    try:
        logger.info("Loading tasksource/ruletaker...")
        ds = load_dataset("tasksource/ruletaker")
        rows = []
        for split, data in ds.items():
            for r in data:
                rows.append({**dict(r), "_split": split})
        save("ruletaker", rows)
    except Exception as e:
        logger.error(f"RuleTaker failed: {e}")

    # LogiGLUE CLUTRR subset
    try:
        logger.info("Loading logicreasoning/logi_glue cluttr config...")
        ds = load_dataset("logicreasoning/logi_glue", "cluttr")
        rows = []
        for split, data in ds.items():
            for r in data:
                rows.append({**dict(r), "_split": split})
        save("cluttr_logiglue", rows)
    except Exception as e:
        logger.error(f"LogiGLUE CLUTRR failed: {e}")

    logger.info("Done.")


if __name__ == "__main__":
    main()
