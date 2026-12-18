#!/usr/bin/env python3
"""Bundle checks : six JSON (stdout) ou objet combiné (--combined)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.contracts import validate
from asset_ia.product.pilot_hicp_checks_bundle import (
    build_pilot_hicp_checks_bundle,
    dump_pilot_hicp_checks_bundle,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Rebuild pilote + bundle verify/preflight/E-15 (même logique que checks.sh).",
    )
    parser.add_argument(
        "--combined",
        action="store_true",
        help="un seul JSON avec les six clés nommées",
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
        bundle = build_pilot_hicp_checks_bundle(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    if args.combined:
        validate("pilot_hicp_checks_bundle.v1.json", bundle)
        json.dump(bundle, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        dump_pilot_hicp_checks_bundle(bundle, sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())