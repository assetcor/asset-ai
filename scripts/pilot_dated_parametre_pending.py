#!/usr/bin/env python3
"""Aperçu ou écriture des valeurs convenues dated_parametre_ipch.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_REPO = Path(__file__).resolve().parents[1]
if str(_REPO / "src") not in sys.path:
    sys.path.insert(0, str(_REPO / "src"))

from asset_ia.product.dated_parametre_pending import (
    apply_pending_dated_parametre,
    preview_pending_dated_parametre,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fiche datée IPCH — valeurs convenues.")
    parser.add_argument(
        "--write",
        action="store_true",
        help="écrit docs/produit/dated_parametre_ipch.json (recorded_at = maintenant UTC)",
    )
    args = parser.parse_args()
    if args.write:
        payload = apply_pending_dated_parametre()
        json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
        return 0
    json.dump(preview_pending_dated_parametre(), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())