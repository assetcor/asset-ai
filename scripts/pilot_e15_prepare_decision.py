#!/usr/bin/env python3
"""Prépare decision_message pour pilot_e15_next_action (review_decision uniquement)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import AssetError
from asset_ia.product.pilot_e15_prepare_decision import prepare_next_decision

_DECISIONS = ("complements", "rejeter")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Message revue pour la prochaine action E-15 (sans append)."
    )
    parser.add_argument("--decision", required=True, choices=_DECISIONS)
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--checklist", required=True, type=Path)
    parser.add_argument(
        "--verify-journal",
        action="store_true",
        help="vérifie le message contre l'index (équivalent journal_append --dry-run)",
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
        payload = prepare_next_decision(
            root,
            decision=args.decision,
            task_id=args.task_id,
            checklist=checklist,
            verify_journal=args.verify_journal,
        )
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        try:
            from asset_ia.product.pilot_e15_playbook_phase import e15_playbook_phase

            hint = e15_playbook_phase(root).get("operator_hint")
            if hint:
                print(f"operator_hint: {hint}", file=sys.stderr)
        except AssetError:
            pass
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())