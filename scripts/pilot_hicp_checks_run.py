#!/usr/bin/env python3
"""Verify + preflight strict + E-15 — un rebuild, six JSON stdout."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_hicp_checks_bundle import (
    build_pilot_hicp_checks_bundle,
    dump_pilot_hicp_checks_bundle,
)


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
        bundle = build_pilot_hicp_checks_bundle(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    dump_pilot_hicp_checks_bundle(bundle, sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())