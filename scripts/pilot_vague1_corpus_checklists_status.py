#!/usr/bin/env python3
"""Worksheets S5.2 sur corpus — rapide (sans rebuild pilote)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.product.pilot_vague1_corpus_checklists import (
    corpus_checklist_status_for_pilot,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--markdown",
        action="store_true",
        help="table Markdown (stdout) au lieu de JSON",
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
    payload = corpus_checklist_status_for_pilot(root)
    if args.markdown:
        lines = [
            "| # | Clé | Présente | true | false | 7/7 |",
            "|---|-----|----------|------|-------|-----|",
        ]
        for row in payload["rows"]:
            lines.append(
                f"| {row['order']} | `{row['canonical_key']}` | "
                f"{'oui' if row['present'] else 'non'} | {row['true_count']} | "
                f"{row['false_count']} | {'oui' if row.get('all_true') else 'non'} |"
            )
        lines.append("")
        lines.append(
            f"Toutes présentes : **{payload['all_present']}** ; "
            f"toutes 7/7 true : **{payload['all_all_true']}**"
        )
        sys.stdout.write("\n".join(lines) + "\n")
    else:
        json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())