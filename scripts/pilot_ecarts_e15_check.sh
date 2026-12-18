#!/usr/bin/env bash
# Vérifie le champ code E-15 dans docs/specs/ecarts.json (sans corpus si snapshot seul).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

python3 -m pytest "${ROOT}/tests/test_ecarts_e15_code_snapshot.py" -q

if [[ -n "${ASSET_IA_CORPUS_ROOT:-}" ]] && [[ -d "${ASSET_IA_CORPUS_ROOT}" ]]; then
  python3 -m pytest "${ROOT}/tests/test_ecarts_e15_hint_alignment.py" -q
else
  echo "ASSET_IA_CORPUS_ROOT absent — skip alignment hint" >&2
fi

echo "pilot_ecarts_e15_check: OK"