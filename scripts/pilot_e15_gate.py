#!/usr/bin/env python3
"""Garde-fou E-15 : preflight strict puis optionnellement blocage humain (code 4)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_e15_progress import e15_gate_blocker_from_status
from asset_ia.product.pilot_e15_status import e15_status

_HUMAN_EXIT = 4


def main() -> int:
    parser = argparse.ArgumentParser(description="Garde-fou technique et humain E-15.")
    parser.add_argument(
        "--require-human-clear",
        action="store_true",
        help="code 4 tant que fiche datée ou décisions de revue restent à traiter",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="imprime le statut E-15 sur stdout (quel que soit le code)",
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
        payload = e15_status(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    if args.json:
        json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    if not payload["strict_preflight_ok"]:
        print("preflight strict en échec", file=sys.stderr)
        return 1
    if args.require_human_clear and payload["human_blockers_remaining"]:
        print("E-15: action humaine requise (fiche datée ou revue)", file=sys.stderr)
        from asset_ia.product.pilot_e15_playbook_phase import e15_playbook_phase

        playbook_hint = e15_playbook_phase(root).get("operator_hint")
        if playbook_hint:
            print(f"operator_hint: {playbook_hint}", file=sys.stderr)
        print(json.dumps(e15_gate_blocker_from_status(payload), ensure_ascii=False), file=sys.stderr)
        return _HUMAN_EXIT
    return 0


if __name__ == "__main__":
    raise SystemExit(main())