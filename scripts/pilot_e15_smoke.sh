#!/usr/bin/env bash
# Smoke opérateur E-15 : preflight strict OK ; code 4 gate = E-15 ouvert (succès smoke).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

PARCOURS_READY="$(python3 "${ROOT}/scripts/pilot_e15_dated_parcours_guard.py" | python3 -c "
import json, sys
print('yes' if json.load(sys.stdin)['parcours_ready'] else 'no')
")"
echo "E-15 parcours_ready: ${PARCOURS_READY}"

SNAPSHOT_JSON="$(python3 "${ROOT}/scripts/pilot_e15_operator_snapshot.py")"
read -r PHASE HINT < <(
  printf '%s' "${SNAPSHOT_JSON}" | python3 -c "
import json, sys
p = json.load(sys.stdin)['playbook_phase']
print(p['phase'], p['operator_hint'])
"
)
echo "E-15 phase: ${PHASE}"
echo "E-15 hint: ${HINT}"
python3 "${ROOT}/scripts/pilot_e15_gate.py" --json > /dev/null
set +e
python3 "${ROOT}/scripts/pilot_e15_gate.py" --require-human-clear > /dev/null 2>&1
gate_human=$?
set -e
if [[ "$gate_human" -eq 0 ]]; then
  echo "E-15: aucun blocker humain restant"
  exit 0
fi
if [[ "$gate_human" -eq 4 ]]; then
  echo "E-15: action humaine requise (smoke technique OK)"
  exit 0
fi
echo "gate inattendu: code ${gate_human}" >&2
exit "$gate_human"