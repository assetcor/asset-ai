#!/usr/bin/env bash
# Lecture seule vague 1 : smoke + dashboard (+ option dry-run six).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

WITH_SIX=0
PREFIX="2026121514"

usage() {
  echo "Usage: $0 [--with-six-dry-run] [--prefix <10-12 chiffres>]" >&2
  exit 2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --with-six-dry-run) WITH_SIX=1; shift ;;
    --prefix) PREFIX="${2:-}"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "option inconnue: $1" >&2; usage ;;
  esac
done

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

bash "${ROOT}/scripts/pilot_vague1_smoke.sh" 2>&1
bash "${ROOT}/scripts/pilot_operator_dashboard.sh" 2>&1

if [[ "${WITH_SIX}" -eq 1 ]]; then
  echo "== six dry-run (plusieurs minutes) ==" >&2
  bash "${ROOT}/scripts/pilot_vague1_six_dry_run.sh" --prefix "${PREFIX}"
fi

echo "pilot_vague1_readonly_suite: OK"