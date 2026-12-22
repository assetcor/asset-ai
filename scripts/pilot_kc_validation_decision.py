#!/usr/bin/env python3
"""Message knowledge.review.decision valider (journal KC séparé, ADR-0025 A)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import AssetError
from asset_ia.messages import accept
from asset_ia.product.hicp_pilot import pilot_kc_validation_decision_from_corpus


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Message validation KC pilote (JSON, decision valider uniquement).",
    )
    parser.add_argument("--item-id", required=True)
    parser.add_argument("--task-id", required=True)
    parser.add_argument(
        "--checklist",
        required=True,
        type=Path,
        help="Worksheet S5.2 (sept booléens, tous true pour valider).",
    )
    args = parser.parse_args()
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "").strip()
    if not raw:
        print("ASSET_IA_CORPUS_ROOT requis", file=sys.stderr)
        return 2
    root = Path(raw)
    if not root.is_dir():
        print("corpus pilote illisible", file=sys.stderr)
        return 2
    checklist = json.loads(args.checklist.read_text(encoding="utf-8"))
    validate("pilot_review_checklist.v1.json", checklist)
    try:
        message = pilot_kc_validation_decision_from_corpus(
            root,
            item_id=args.item_id,
            task_id=args.task_id,
            checklist=checklist,
        )
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    accept(message)
    json.dump(message, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())