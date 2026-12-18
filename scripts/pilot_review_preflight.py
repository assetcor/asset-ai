#!/usr/bin/env python3
"""État revue pilote avant décision (JSON sur stdout). Aucune décision n'est posée."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_preflight import preflight_public, strict_preflight_issues


def main() -> int:
    parser = argparse.ArgumentParser(description="État revue pilote IPCH avant décision.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="code 1 si empreintes non alignées ou journal périmé",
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
        payload = preflight_public(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    if args.strict:
        reason = strict_preflight_issues(payload)
        if reason:
            print(reason, file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())