#!/usr/bin/env python3
"""Prépare les messages revue pour toutes les fiches under_review (sans append journal)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import AssetError
from asset_ia.product.pilot_e15_prepare_decision import prepare_review_bundle

_DECISIONS = ("complements", "rejeter")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bundle decision_message pour chaque review_decision en attente."
    )
    parser.add_argument("--decision", required=True, choices=_DECISIONS)
    parser.add_argument(
        "--task-id-prefix",
        required=True,
        help="chiffres seuls (sans task-) ; suffixe 01, 02, … → task-<prefix><suffix>",
    )
    parser.add_argument("--checklist", required=True, type=Path)
    parser.add_argument(
        "--no-verify-journal",
        action="store_true",
        help="ne pas appeler verify_message_against_pilot_index",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        help="écrit bundle.json et un fichier JSON par decision_message",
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
    print(
        "Préparation (un rebuild pilote, ~10–15 s)…",
        file=sys.stderr,
    )
    try:
        bundle = prepare_review_bundle(
            root,
            decision=args.decision,
            task_id_prefix=args.task_id_prefix,
            checklist=checklist,
            verify_journal=not args.no_verify_journal,
        )
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    if args.out_dir is not None:
        out = args.out_dir
        out.mkdir(parents=True, exist_ok=True)
        (out / "bundle.json").write_text(
            json.dumps(bundle, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        for row in bundle["items"]:
            safe = row["item_id"].replace("/", "_")
            path = out / f"{safe}.json"
            path.write_text(
                json.dumps(row["prepared"]["decision_message"], ensure_ascii=False, indent=2)
                + "\n",
                encoding="utf-8",
            )
    json.dump(bundle, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())