#!/usr/bin/env python3
"""JSON modèle pour enregistrer une décision ADR-0024 (humain, hors dépôt git par défaut)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_adr_0024_worksheet_template import adr_0024_worksheet_template_payload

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
        payload = adr_0024_worksheet_template_payload(root, repo_root=ROOT)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())