#!/usr/bin/env python3
"""JSON : suggestion pour le champ code E-15 dans docs/specs/ecarts.json (lecture seule)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_ecart_hint import ecart_code_hint_payload
from asset_ia.product.pilot_e15_progress import e15_progress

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
        progress = e15_progress(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    gate = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "pilot_e15_gate.py"), "--require-human-clear"],
        capture_output=True,
        env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
    )
    gate_clear = gate.returncode == 0
    suite_note = os.environ.get("PILOT_ECART_SUITE_NOTE", "").strip() or None
    payload = ecart_code_hint_payload(
        progress, gate_clear=gate_clear, suite_note=suite_note
    )
    validate("pilot_e15_ecart_code_hint.v1.json", payload)
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())