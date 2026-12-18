#!/usr/bin/env bash
# Après saisie humaine expires_on : rejoue K, checks, affiche phase (skip doux si datée absente).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

GUARD_JSON="$(python3 "${ROOT}/scripts/pilot_e15_dated_parcours_guard.py")"
READY="$(printf '%s' "${GUARD_JSON}" | python3 -c "import json,sys; print('yes' if json.load(sys.stdin)['parcours_ready'] else 'no')")"
if [[ "${READY}" != "yes" ]]; then
  REASON="$(printf '%s' "${GUARD_JSON}" | python3 -c "import json,sys; print(json.load(sys.stdin).get('skip_reason') or '')")"
  echo "Fiche datée non prête — pilot_e15_smoke.sh"
  [[ -n "${REASON}" ]] && echo "${REASON}"
  exit 0
fi

python3 -m pytest "${ROOT}/tests/e2e/test_parcours_k_hicp_dated_import.py" -q
bash "${ROOT}/scripts/pilot_hicp_checks.sh" > /dev/null
PHASE_JSON="$(python3 "${ROOT}/scripts/pilot_e15_playbook_phase.py")"
PHASE="$(printf '%s' "${PHASE_JSON}" | python3 -c "import json,sys; print(json.load(sys.stdin)['phase'])")"
if [[ "${PHASE}" == "dated_fiche" ]]; then
  echo "phase inattendue: dated_fiche malgré import_ready" >&2
  exit 1
fi
echo "Post-datée OK — phase: ${PHASE}"
printf '%s\n' "${PHASE_JSON}"