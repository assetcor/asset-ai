#!/usr/bin/env python3
"""Vérifie le rebuild pilote vs l'écran déposé (JSON + code de sortie)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import AssetError
from asset_ia.product.pilot_preflight import (
    check_deposited_pilot_invariants,
    preflight_public,
    strict_preflight_issues,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Rebuild pilote vs écran déposé.")
    parser.add_argument(
        "--pristine-deposited",
        action="store_true",
        help="exige l'état dépôt initial (journal vide, six en revue) — hors checks.sh après append",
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
    try:
        block = preflight_public(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    payload = {
        "screen_digests_aligned": block["screen_digests_aligned"],
        "in_review_count": len(block["in_review"]),
        "publishable": block["publishable"],
        "review_journal_line_count": block["review_journal"]["line_count"],
    }
    validate("pilot_screen_verify.v1.json", payload)
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    reason = strict_preflight_issues(block)
    if reason:
        print(reason, file=sys.stderr)
        return 1
    if not block["screen_digests_aligned"]:
        print("empreintes différentes de l'écran déposé", file=sys.stderr)
        return 1
    if args.pristine_deposited:
        try:
            check_deposited_pilot_invariants(block)
        except AssetError as error:
            print(f"{error.code}: {error.cause}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())