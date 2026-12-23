#!/usr/bin/env bash
# Validation KC une fiche (ADR-0025) : decision valider + append journal séparé.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

DRY_RUN=1
TASK_ID=""
ITEM_ID=""
CHECKLIST=""

usage() {
  echo "Usage: $0 --item-id <clé> --task-id <task-...> [--checklist path] [--write]" >&2
  echo "  défaut : --dry-run ; checklist = worksheet S5.2 signée sur corpus si présente" >&2
  exit 2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --task-id) TASK_ID="${2:-}"; shift 2 ;;
    --item-id) ITEM_ID="${2:-}"; shift 2 ;;
    --checklist) CHECKLIST="${2:-}"; shift 2 ;;
    --write) DRY_RUN=0; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage ;;
    *) echo "option inconnue: $1" >&2; usage ;;
  esac
done

[[ -n "${ITEM_ID}" && -n "${TASK_ID}" ]] || usage

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

if [[ -z "${CHECKLIST}" ]]; then
  CHECKLIST="$(python3 -c "
import os, sys
from pathlib import Path
from asset_ia.product.pilot_vague1_corpus_checklists import signed_checklist_relative_path
root = Path(os.environ['ASSET_IA_CORPUS_ROOT'])
rel = signed_checklist_relative_path(root, sys.argv[1])
if rel is None:
    raise SystemExit(3)
print(rel)
" "${ITEM_ID}")" || {
    echo "worksheet S5.2 absente ou invalide pour ${ITEM_ID}" >&2
    exit 2
  }
fi

if [[ -f "${CHECKLIST}" ]]; then
  CHECKLIST_PATH="${CHECKLIST}"
elif [[ -f "${ASSET_IA_CORPUS_ROOT}/${CHECKLIST}" ]]; then
  CHECKLIST_PATH="${ASSET_IA_CORPUS_ROOT}/${CHECKLIST}"
else
  echo "checklist introuvable: ${CHECKLIST}" >&2
  exit 2
fi

TMP="$(mktemp -t pilot-kc-validation.XXXXXX.json)"
trap 'rm -f "${TMP}"' EXIT

python3 "${ROOT}/scripts/pilot_kc_validation_decision.py" \
  --item-id "${ITEM_ID}" \
  --task-id "${TASK_ID}" \
  --checklist "${CHECKLIST_PATH}" > "${TMP}"

echo "kc_validation_step: fiche=${ITEM_ID} checklist=${CHECKLIST}"

if [[ "${DRY_RUN}" -eq 1 ]]; then
  python3 "${ROOT}/scripts/pilot_kc_validation_journal_append.py" --dry-run --message "${TMP}"
  echo "kc_validation_step: dry-run OK — ajouter --write pour journaliser sur le corpus"
  exit 0
fi

python3 "${ROOT}/scripts/pilot_kc_validation_journal_append.py" --message "${TMP}"
if ! python3 "${ROOT}/scripts/pilot_vague1_publication_preflight.py" >"${TMP}.preflight.json"; then
  echo "preflight échoué après append KC" >&2
  cat "${TMP}.preflight.json" >&2 || true
  exit 1
fi
python3 -c "
import json, sys
p = json.load(open(sys.argv[1], encoding='utf-8'))
print('kc_validated_count', p['kc_validated_count'])
" "${TMP}.preflight.json"