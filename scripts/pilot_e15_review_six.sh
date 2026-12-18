#!/usr/bin/env bash
# Journal vide : dry-run valide les six messages (bundle). Append : une fiche par tour jusqu'à épuisement.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

PREFIX="${1:-2026121019}"
DECISION="${PILOT_E15_DECISION:-rejeter}"
CHECKLIST="${PILOT_E15_CHECKLIST:-${ROOT}/tests/fixtures/pilot_checklist_rejeter.json}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

APPEND=0
if [[ "${PILOT_E15_I_CONFIRM_JOURNAL_APPEND:-}" == "1" ]]; then
  APPEND=1
  echo "mode append ACTIF (journal corpus)" >&2
else
  echo "mode dry-run : bundle + verify sur les six fiches (journal inchangé)" >&2
fi

if [[ "${APPEND}" -eq 0 ]]; then
  BUNDLE_DIR="$(mktemp -d -t pilot-review-bundle.XXXXXX)"
  trap 'rm -rf "${BUNDLE_DIR}"' EXIT
  python3 "${ROOT}/scripts/pilot_e15_prepare_review_bundle.py" \
    --decision "${DECISION}" \
    --task-id-prefix "${PREFIX}" \
    --checklist "${CHECKLIST}" \
    --out-dir "${BUNDLE_DIR}" > /dev/null
  bash "${ROOT}/scripts/pilot_e15_review_bundle_dry_run_append.sh" "${BUNDLE_DIR}"
  echo "six dry-run OK — export PILOT_E15_I_CONFIRM_JOURNAL_APPEND=1 puis relancer ce script pour append + gate"
  exit 0
fi

INDEX=0
while true; do
  KIND="$(python3 "${ROOT}/scripts/pilot_e15_next_action.py" | python3 -c "import json,sys; print(json.load(sys.stdin)['action']['kind'])")"
  if [[ "${KIND}" != "review_decision" ]]; then
    echo "next_action=${KIND} — boucle append terminée"
    break
  fi
  INDEX=$((INDEX + 1))
  if [[ "${INDEX}" -gt 6 ]]; then
    echo "plafond six append atteint" >&2
    exit 1
  fi
  TASK_ID="$(python3 "${ROOT}/scripts/pilot_e15_suggest_task_ids.py" "${PREFIX}" --count "${INDEX}" | tail -n 1)"
  echo "=== append ${INDEX}/6 ${TASK_ID} ==="
  bash "${ROOT}/scripts/pilot_e15_review_step.sh" \
    --task-id "${TASK_ID}" \
    --decision "${DECISION}" \
    --checklist "${CHECKLIST}"
done

bash "${ROOT}/scripts/pilot_e15_human_closure_check.sh"