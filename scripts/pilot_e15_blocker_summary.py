#!/usr/bin/env python3
"""Résumé blocage E-15 : fiche produit ; + corpus si ASSET_IA_CORPUS_ROOT."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_e15_blocker_summary import e15_blocker_summary


def main() -> int:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "").strip()
    root: Path | None = None
    if raw:
        root = Path(raw)
        if not root.is_dir():
            print("corpus pilote illisible", file=sys.stderr)
            return 2
    try:
        payload = e15_blocker_summary(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())