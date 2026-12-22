#!/usr/bin/env bash
# Sous-ensemble e2e post-E-15 (~3 min avec corpus déposé).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

PY="${ROOT}/.venv/bin/python3"
if [[ ! -x "${PY}" ]]; then
  PY=python3
fi

"${PY}" -m pytest -q --tb=short \
  "${ROOT}/tests/e2e/test_pilot_vague1_publication_preflight_deposited.py" \
  "${ROOT}/tests/e2e/test_pilot_e15_operator_snapshot_deposited.py" \
  "${ROOT}/tests/e2e/test_pilot_vague1_operator_snapshot_deposited.py" \
  "${ROOT}/tests/e2e/test_pilot_e15_gate_checks_bundle_deposited.py" \
  "${ROOT}/tests/test_pilot_e15_progress_journal_replay.py" \
  "${ROOT}/tests/e2e/test_pilot_vague1_publication_packet_index_deposited.py" \
  "${ROOT}/tests/e2e/test_pilot_kc_validation_decision_deposited.py" \
  "${ROOT}/tests/e2e/test_pilot_kc_validation_step_deposited.py"

echo "pilot_post_e15_e2e_key: OK"