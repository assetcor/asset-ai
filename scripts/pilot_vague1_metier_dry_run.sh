#!/usr/bin/env bash
# Dry-run définition + méthode contributions (fiches #5 et #3 de la file).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

PREFIX="2026121514"

usage() {
  echo "Usage: $0 [--prefix <10-12 chiffres>]" >&2
  exit 2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --prefix) PREFIX="${2:-}"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "option inconnue: $1" >&2; usage ;;
  esac
done

if [[ ! "${PREFIX}" =~ ^[0-9]{10,12}$ ]]; then
  echo "prefix invalide" >&2
  exit 2
fi

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

REMAINING="$(
  python3 "${ROOT}/scripts/pilot_vague1_priorities.py" | python3 -c "
import json, sys
print(int(json.load(sys.stdin).get('review_queue_remaining', 0)))
"
)"
if [[ "${REMAINING}" -eq 0 ]]; then
  echo "pilot_vague1_metier_dry_run: skip — file vide" >&2
  echo "pilot_vague1_metier_dry_run: OK (0 fiche)" >&2
  exit 0
fi

STEP="${ROOT}/scripts/pilot_vague1_review_step.sh"

if python3 -c "
from pathlib import Path
import os
from asset_ia.product.pilot_adr_0024_corpus_worksheet import contribution_checklist_relative_path
raw = os.environ.get('ASSET_IA_CORPUS_ROOT', '')
root = Path(raw)
print(contribution_checklist_relative_path(root) or '')
" 2>/dev/null | grep -q .; then
  echo "pilot_vague1_metier_dry_run: contribution — checklist corpus ADR-0024 option A" >&2
else
  echo "pilot_vague1_metier_dry_run: contribution — fixture dépôt (ADR-0024 ou checklist corpus absente)" >&2
fi

# File #3 et #5 — suffixes …13 et …15
SPECS=(
  "ck.inflation.contribution_to_hicp:${PREFIX}13"
  "ck.inflation.hicp_euro_area:${PREFIX}15"
)

for SPEC in "${SPECS[@]}"; do
  KEY="${SPEC%%:*}"
  SUFFIX="${SPEC##*:}"
  TID="task-${SUFFIX}"
  echo "== ${KEY} ${TID} =="
  bash "${STEP}" --item-id "${KEY}" --task-id "${TID}" --dry-run
done

echo "pilot_vague1_metier_dry_run: OK (2 fiches, aucun append)"