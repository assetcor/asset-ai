#!/usr/bin/env python3
"""Append une validation KC dans notes/pilot_kc_validation_journal.jsonl."""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.clock import iso_utc
from asset_ia.errors import AssetError
from asset_ia.messages import accept
from asset_ia.product.pilot_kc_validation_journal import (
    append_kc_validation_entry,
    verify_kc_validation_message_against_pilot,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Append une ligne dans notes/pilot_kc_validation_journal.jsonl.",
    )
    parser.add_argument(
        "--message",
        required=True,
        type=Path,
        help="JSON knowledge.review.decision (sortie de pilot_kc_validation_decision.py).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="vérifie le message sans écrire le journal KC",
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
    message = json.loads(args.message.read_text(encoding="utf-8"))
    accept(message)
    recorded_at = iso_utc(datetime.now(timezone.utc))
    try:
        if args.dry_run:
            verify_kc_validation_message_against_pilot(root, message)
            print("dry-run ok")
            return 0
        path = append_kc_validation_entry(root, message, recorded_at=recorded_at)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    print(str(path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())