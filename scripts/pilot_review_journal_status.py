#!/usr/bin/env python3
"""Résumé du journal de revue pilote (JSON sur stdout)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from asset_ia.product.pilot_review_journal import journal_summary


def main() -> int:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "").strip()
    if not raw:
        print("ASSET_IA_CORPUS_ROOT requis", file=sys.stderr)
        return 2
    root = Path(raw)
    if not root.is_dir():
        print("corpus pilote illisible", file=sys.stderr)
        return 2
    json.dump(journal_summary(root), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())