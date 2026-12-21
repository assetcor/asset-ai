#!/usr/bin/env bash
# Worksheets S5.2 sur corpus (rapide, sans rebuild).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

exec python3 "${ROOT}/scripts/pilot_vague1_corpus_checklists_status.py" "$@"