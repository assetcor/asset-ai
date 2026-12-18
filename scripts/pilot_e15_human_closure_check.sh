#!/usr/bin/env bash
# Lecture seule : checks + progression + code gate (0 = E-15 levé côté outillage).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

bash "${ROOT}/scripts/pilot_hicp_checks.sh" > /dev/null
python3 "${ROOT}/scripts/pilot_e15_progress.py"
GATE=0
python3 "${ROOT}/scripts/pilot_e15_gate.py" --require-human-clear > /dev/null 2>&1 || GATE=$?
if [[ "${GATE}" -eq 0 ]]; then
  echo "E-15 gate: levée technique OK (code 0)"
  echo "E-15 ecart: recopier suggested_code de pilot_e15_ecart_code_hint.py dans docs/specs/ecarts.json"
  python3 "${ROOT}/scripts/pilot_e15_ecart_code_hint.py"
else
  echo "E-15 gate: encore ouvert (code ${GATE})"
  echo "== attention pilote (lecture seule) =="
  bash "${ROOT}/scripts/pilot_operator_dashboard.sh" 2>&1 | grep '^pilot_operator_dashboard:' || true
fi
exit "${GATE}"