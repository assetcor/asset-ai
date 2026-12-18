#!/usr/bin/env bash
# Pré-vol publication KC (six fiches) : gates E-15 + file vide + expires_on.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

WITH_READONLY=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --with-readonly) WITH_READONLY=1; shift ;;
    -h|--help)
      echo "Usage: $0 [--with-readonly]" >&2
      exit 2
      ;;
    *) echo "option inconnue: $1" >&2; exit 2 ;;
  esac
done

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

if [[ "${WITH_READONLY}" -eq 1 ]]; then
  bash "${ROOT}/scripts/pilot_ipch_readonly_suite.sh"
fi

python3 "${ROOT}/scripts/pilot_vague1_publication_preflight.py"
echo "pilot_vague1_publication_preflight: OK"