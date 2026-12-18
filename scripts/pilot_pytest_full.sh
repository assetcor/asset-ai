#!/usr/bin/env bash
# Suite pytest complète (~25 min mesuré, 1032/16). Ne pas chaîner | tail sur la sortie.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=scripts/pilot_pytest_common.sh
source "${ROOT}/scripts/pilot_pytest_common.sh"

NO_LOG=0
EXTRA=()

usage() {
  echo "Usage: $0 [--no-log] [-- pytest-args…]" >&2
  exit 2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --no-log) NO_LOG=1; shift ;;
    --) shift; EXTRA=("$@"); break ;;
    -h|--help) usage ;;
    *) EXTRA+=("$1"); shift ;;
  esac
done

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis (e2e pilote déposé)" >&2
  exit 2
fi

ARGS=(-q)
if ((${#EXTRA[@]} > 0)); then
  ARGS+=("${EXTRA[@]}")
fi

if [[ "${NO_LOG}" -eq 1 ]]; then
  export PYTHONUNBUFFERED=1
  bin="$(pilot_pytest_bin "${ROOT}")"
  if [[ "${bin}" == python3* ]]; then
    # shellcheck disable=SC2086
    exec ${bin} "${ARGS[@]}"
  fi
  exec "${bin}" "${ARGS[@]}"
fi

LOG="${ROOT}/.pytest-full-last.log"
if ! pilot_pytest_run "${ROOT}" "${LOG}" -- "${ARGS[@]}"; then
  echo "pilot_pytest_full: FAIL (voir ${LOG})" >&2
  exit 1
fi
echo "pilot_pytest_full: OK"