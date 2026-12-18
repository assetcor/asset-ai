#!/usr/bin/env python3
"""JSON : snapshot opérateur vague 1 (priorités + hints, lecture seule)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_vague1_operator_snapshot import operator_vague1_snapshot

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "").strip()
    if not raw:
        print("ASSET_IA_CORPUS_ROOT requis", file=sys.stderr)
        return 2
    root = Path(raw)
    if not root.is_dir():
        print("corpus pilote illisible", file=sys.stderr)
        return 2
    try:
        payload = operator_vague1_snapshot(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())