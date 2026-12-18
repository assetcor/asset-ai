#!/usr/bin/env python3
"""Message knowledge.review.decision pilote (JSON sur stdout). Jamais dispatché ici."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import AssetError
from asset_ia.messages import accept
from asset_ia.product.hicp_pilot import pilot_review_decision_from_corpus

DECISIONS = ("complements", "rejeter")


def main() -> int:
    parser = argparse.ArgumentParser(description="Message de revue pilote IPCH (JSON).")
    parser.add_argument("--item-id", required=True)
    parser.add_argument("--decision", required=True, choices=DECISIONS)
    parser.add_argument("--task-id", required=True)
    parser.add_argument(
        "--checklist",
        required=True,
        type=Path,
        help="Fichier JSON des sept cases (booléennes).",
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
        message = pilot_review_decision_from_corpus(
            root,
            item_id=args.item_id,
            decision=args.decision,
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