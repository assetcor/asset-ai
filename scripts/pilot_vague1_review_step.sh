#!/usr/bin/env bash
# Prochaine fiche vague 1 : review_decision puis append (--dry-run par défaut).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

DRY_RUN=1
DECISION="complements"
TASK_ID=""
ITEM_ID=""
CHECKLIST=""

usage() {
  echo "Usage: $0 --task-id <task-...> [--item-id <clé>] [--decision complements|rejeter] [--checklist path] [--write]" >&2
  echo "  défaut : --dry-run ; --write pour append journal réel" >&2
  exit 2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --task-id) TASK_ID="${2:-}"; shift 2 ;;
    --item-id) ITEM_ID="${2:-}"; shift 2 ;;
    --decision) DECISION="${2:-}"; shift 2 ;;
    --checklist) CHECKLIST="${2:-}"; shift 2 ;;
    --write) DRY_RUN=0; shift ;;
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

NEXT_JSON="$(python3 "${ROOT}/scripts/pilot_vague1_next_action.py")"
if [[ -z "${ITEM_ID}" ]]; then
  ITEM_ID="$(printf '%s' "${NEXT_JSON}" | python3 -c "
import json, sys
a = json.load(sys.stdin).get('action')
if not a:
    sys.exit(2)
print(a['canonical_key'])
")" || {
    echo "aucune fiche vague1 en file" >&2
    exit 1
  }
fi

if [[ -z "${CHECKLIST}" ]]; then
  CHECKLIST="$(printf '%s' "${NEXT_JSON}" | python3 -c "
import json, sys
a = json.load(sys.stdin).get('action') or {}
key = sys.argv[1]
if a.get('canonical_key') == key and a.get('checklist_fixture'):
    print(a['checklist_fixture'])
else:
    import os
    from pathlib import Path
    from asset_ia.product.pilot_vague1_next_action import default_checklist_fixture
    raw = os.environ.get('ASSET_IA_CORPUS_ROOT', '').strip()
    root = Path(raw) if raw else None
    print(default_checklist_fixture(key, corpus_root=root))
" "${ITEM_ID}")"
fi

if [[ -f "${CHECKLIST}" ]]; then
  CHECKLIST_PATH="${CHECKLIST}"
elif [[ -f "${ROOT}/${CHECKLIST}" ]]; then
  CHECKLIST_PATH="${ROOT}/${CHECKLIST}"
elif [[ -n "${ASSET_IA_CORPUS_ROOT:-}" && -f "${ASSET_IA_CORPUS_ROOT}/${CHECKLIST}" ]]; then
  CHECKLIST_PATH="${ASSET_IA_CORPUS_ROOT}/${CHECKLIST}"
else
  echo "checklist introuvable: ${CHECKLIST}" >&2
  exit 2
fi

TMP="$(mktemp -t pilot-vague1-review.XXXXXX.json)"
trap 'rm -f "${TMP}"' EXIT

python3 "${ROOT}/scripts/pilot_review_decision.py" \
  --item-id "${ITEM_ID}" \
  --decision "${DECISION}" \
  --task-id "${TASK_ID}" \
  --checklist "${CHECKLIST_PATH}" > "${TMP}"

echo "vague1_review_step: fiche=${ITEM_ID} decision=${DECISION} checklist=${CHECKLIST}"

if [[ "${DRY_RUN}" -eq 1 ]]; then
  python3 "${ROOT}/scripts/pilot_review_journal_append.py" --dry-run --message "${TMP}"
  echo "vague1_review_step: dry-run OK — ajouter --write pour journaliser"
  exit 0
fi

python3 "${ROOT}/scripts/pilot_review_journal_append.py" --message "${TMP}"
python3 "${ROOT}/scripts/pilot_vague1_priorities.py" | python3 -c "
import json, sys
p = json.load(sys.stdin)['e15_outillage']
print('journal_line_count', p.get('journal_line_count'))
"