#!/usr/bin/env python3
"""Phase playbook E-15 (alignée sur next_action)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_e15_playbook_phase import e15_playbook_phase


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
        payload = e15_playbook_phase(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())