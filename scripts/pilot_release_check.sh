#!/usr/bin/env bash
# Contrôles lecture seule avant publication KC / tag (sans pytest long).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

WITH_E2E_KEY=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --with-e2e-key) WITH_E2E_KEY=1; shift ;;
    -h|--help)
      echo "Usage: $0 [--with-e2e-key]" >&2
      echo "  Chaîne: readonly + ecarts + publication preflight (+ post_e15 e2e ~5 min)" >&2
      exit 2
      ;;
    *) echo "option inconnue: $1" >&2; exit 2 ;;
  esac
done

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

bash "${ROOT}/scripts/pilot_ipch_readonly_suite.sh"
bash "${ROOT}/scripts/pilot_ecarts_e15_check.sh"
bash "${ROOT}/scripts/pilot_vague1_publication_preflight.sh"
python3 "${ROOT}/scripts/pilot_vague1_publication_packet_index.py" >/dev/null

if [[ "${WITH_E2E_KEY}" -eq 1 ]]; then
  bash "${ROOT}/scripts/pilot_post_e15_e2e_key.sh"
fi

echo "pilot_release_check: OK"