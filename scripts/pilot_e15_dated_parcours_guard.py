#!/usr/bin/env python3
"""JSON garde parcours K (import_ready fiche datée produit)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

_REPO = Path(__file__).resolve().parents[1]
if str(_REPO / "src") not in sys.path:
    sys.path.insert(0, str(_REPO / "src"))

from asset_ia.product.pilot_e15_dated_parcours_guard import dated_parcours_guard_payload


def main() -> int:
    json.dump(dated_parcours_guard_payload(), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())