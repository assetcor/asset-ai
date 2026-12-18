#!/usr/bin/env bash
# Dry-run revue des quatre règles (#1,#2,#4,#6) — sans append journal.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

# Préfixe numérique : task-ids = task-${PREFIX}11 .. 16 (convention revue-regles)
PREFIX="2026121514"

usage() {
  echo "Usage: $0 [--prefix <10-12 chiffres>]" >&2
  echo "  ex. --prefix 2026121514 → task-202612151411 … 416" >&2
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
  echo "prefix invalide (10-12 chiffres)" >&2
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
  echo "pilot_vague1_rules_dry_run: skip — file vide" >&2
  echo "pilot_vague1_rules_dry_run: OK (0 fiche under_review)"
  exit 0
fi

# Ordre file : #1,#2,#4,#6 — suffixes …11,12,14,16 (…13/15 = contribution / définition)
SPECS=(
  "ck.inflation.biens_hors_energie_label:${PREFIX}11"
  "ck.inflation.classification_break:${PREFIX}12"
  "ck.inflation.cutoff_september_2026:${PREFIX}14"
  "ck.inflation.non_energy_components_label:${PREFIX}16"
)

STEP="${ROOT}/scripts/pilot_vague1_review_step.sh"
for SPEC in "${SPECS[@]}"; do
  KEY="${SPEC%%:*}"
  SUFFIX="${SPEC##*:}"
  TID="task-${SUFFIX}"
  echo "== ${KEY} ${TID} =="
  bash "${STEP}" --item-id "${KEY}" --task-id "${TID}" --dry-run
done

echo "pilot_vague1_rules_dry_run: OK (4 fiches, aucun append)"