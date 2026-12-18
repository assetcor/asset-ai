#!/usr/bin/env python3
"""État de la fiche datée IPCH (dépôt produit, sans corpus)."""

from __future__ import annotations

import json
import sys

from asset_ia.errors import AssetError
from asset_ia.product.pilot_e15_status import dated_fiche_status


def main() -> int:
    try:
        payload = dated_fiche_status()
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())