#!/usr/bin/env bash
# Une fiche : prepare (verify-journal) puis append pour la prochaine review_decision.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

DRY_RUN=0
DECISION="rejeter"
TASK_ID=""
CHECKLIST="${ROOT}/tests/fixtures/pilot_checklist_rejeter.json"

usage() {
  echo "Usage: $0 --task-id <task-...> [--decision rejeter|complements] [--checklist path] [--dry-run]" >&2
  exit 2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --task-id) TASK_ID="${2:-}"; shift 2 ;;
    --decision) DECISION="${2:-}"; shift 2 ;;
    --checklist) CHECKLIST="${2:-}"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage ;;
    *) echo "option inconnue: $1" >&2; usage ;;
  esac
done

[[ -n "${TASK_ID}" ]] || usage

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

NEXT_JSON="$(python3 "${ROOT}/scripts/pilot_e15_next_action.py")"
KIND="$(printf '%s' "${NEXT_JSON}" | python3 -c "import json,sys; print(json.load(sys.stdin)['action']['kind'])")"
if [[ "${KIND}" != "review_decision" ]]; then
  echo "next_action=${KIND} — pas de revue à journaliser" >&2
  printf '%s\n' "${NEXT_JSON}" >&2
  exit 1
fi

ITEM_ID="$(printf '%s' "${NEXT_JSON}" | python3 -c "import json,sys; print(json.load(sys.stdin)['action']['item_id'])")"
TMP="$(mktemp -t pilot-review-prep.XXXXXX.json)"
trap 'rm -f "${TMP}" "${MSG:-}"' EXIT
MSG=""

python3 "${ROOT}/scripts/pilot_e15_prepare_decision.py" \
  --decision "${DECISION}" \
  --task-id "${TASK_ID}" \
  --checklist "${CHECKLIST}" \
  --verify-journal > "${TMP}"

MSG="$(mktemp -t pilot-review-msg.XXXXXX.json)"
python3 -c "
import json, sys
from pathlib import Path
prep = json.loads(Path(sys.argv[1]).read_text())
json.dump(prep['decision_message'], Path(sys.argv[2]).open('w'), ensure_ascii=False, indent=2)
print(prep['decision_message']['payload']['item_id'])
" "${TMP}" "${MSG}"

echo "fiche: ${ITEM_ID} (prepare OK)"

if [[ "${DRY_RUN}" -eq 1 ]]; then
  python3 "${ROOT}/scripts/pilot_review_journal_append.py" --dry-run --message "${MSG}"
  echo "dry-run OK — relancer sans --dry-run pour journaliser"
  exit 0
fi

python3 "${ROOT}/scripts/pilot_review_journal_append.py" --message "${MSG}"
python3 "${ROOT}/scripts/pilot_e15_progress.py"