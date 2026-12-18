#!/usr/bin/env bash
# Lecture seule pilote IPCH : E-15 smoke + vague 1 (smoke + dashboard).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

WITH_SIX=0
PREFIX="2026121514"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --with-six-dry-run) WITH_SIX=1; shift ;;
    --prefix) PREFIX="${2:-}"; shift 2 ;;
    -h|--help)
      echo "Usage: $0 [--with-six-dry-run] [--prefix …]" >&2
      exit 2
      ;;
    *) echo "option inconnue: $1" >&2; exit 2 ;;
  esac
done

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

echo "== E-15 smoke =="
bash "${ROOT}/scripts/pilot_e15_smoke.sh"

echo "== vague 1 =="
if [[ "${WITH_SIX}" -eq 1 ]]; then
  bash "${ROOT}/scripts/pilot_vague1_readonly_suite.sh" --with-six-dry-run --prefix "${PREFIX}"
else
  bash "${ROOT}/scripts/pilot_vague1_readonly_suite.sh"
fi

echo "pilot_ipch_readonly_suite: OK"