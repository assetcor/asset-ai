#!/usr/bin/env python3
"""Relecture SD pilote (transcription + Ribe vs contrôle épinglé)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_hicp_sd_reverify import reverify_deposited_sd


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
        payload = reverify_deposited_sd(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    if not payload["communique_primary_present"]:
        return 1
    if not payload["differential_matches_pinned_controle"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())