#!/usr/bin/env bash
# Vérification rapide outillage E-15 (sans suite complète ~16 min).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

echo "== blocker summary =="
if [[ -n "${ASSET_IA_CORPUS_ROOT:-}" ]] && [[ -d "${ASSET_IA_CORPUS_ROOT}" ]]; then
  python3 "${ROOT}/scripts/pilot_e15_blocker_summary.py"
else
  env -u ASSET_IA_CORPUS_ROOT python3 "${ROOT}/scripts/pilot_e15_blocker_summary.py"
fi

echo "== matrice 7.1 + unitaires E-15 =="
python3 -m pytest \
  "${ROOT}/tests/test_p71_matrix.py" \
  "${ROOT}/tests/test_pilot_e15_dated_parcours_guard.py" \
  "${ROOT}/tests/test_pilot_e15_blocker_summary.py" \
  "${ROOT}/tests/test_pilot_gate_stderr.py" \
  "${ROOT}/tests/test_scripts_pilot_e15_dated_guard_cli.py" \
  "${ROOT}/tests/test_scripts_pilot_e15_ecart_code_hint_cli.py" \
  "${ROOT}/tests/test_scripts_pilot_pytest_full.py" \
  "${ROOT}/tests/test_scripts_pilot_pytest_quick.py" \
  "${ROOT}/tests/test_pilot_pytest_quick_scope.py" \
  "${ROOT}/tests/test_pilot_e15_parcours_k_precondition.py" \
  "${ROOT}/tests/test_pilot_e15_ecart_hint.py" \
  "${ROOT}/tests/test_ecarts_e15_code_snapshot.py" \
  "${ROOT}/tests/test_scripts_pilot_vague1_cli_bundle.py" \
  "${ROOT}/tests/test_scripts_pilot_ipch_readonly_suite.py" \
  "${ROOT}/tests/test_scripts_pilot_ecarts_e15_check.py" \
  "${ROOT}/tests/test_pilot_vague1_contracts_present.py" \
  "${ROOT}/tests/test_scripts_from_cli_index.py" \
  "${ROOT}/tests/test_pilot_produit_index_docs.py" \
  "${ROOT}/tests/test_scripts_pilot_prochaines_actions.py" \
  "${ROOT}/tests/test_scripts_pilot_post_e15_e2e_key.py" \
  "${ROOT}/tests/test_scripts_pilot_publication_preflight_shell.py" \
  "${ROOT}/tests/test_scripts_pilot_release_check.py" \
  -q

if [[ -n "${ASSET_IA_CORPUS_ROOT:-}" ]] && [[ -d "${ASSET_IA_CORPUS_ROOT}" ]]; then
  echo "== relecture SD déposé =="
  python3 "${ROOT}/scripts/pilot_hicp_reverify_deposited_sd.py"
  echo "== smoke corpus déposé =="
  bash "${ROOT}/scripts/pilot_e15_smoke.sh"
  echo "== vague 1 + dashboard =="
  bash "${ROOT}/scripts/pilot_vague1_smoke.sh"
  bash "${ROOT}/scripts/pilot_vague1_readonly_suite.sh" 2>&1
  echo "== ecarts E-15 =="
  bash "${ROOT}/scripts/pilot_ecarts_e15_check.sh"
  echo "== publication KC preflight =="
  python3 "${ROOT}/scripts/pilot_vague1_publication_preflight.py" >/dev/null
  echo "== unitaires dashboard / vague1 (rapides) =="
  python3 -m pytest \
    "${ROOT}/tests/test_pilot_vague1_dated_expiry_flags.py" \
    "${ROOT}/tests/test_pilot_vague1_human_attention.py" \
    "${ROOT}/tests/test_pilot_operator_dashboard_attention.py" \
    "${ROOT}/tests/test_pilot_operator_review_queue_head.py" \
    "${ROOT}/tests/test_scripts_pilot_operator_dashboard.py" \
    "${ROOT}/tests/test_scripts_pilot_vague1_operator_snapshot.py" \
    "${ROOT}/tests/test_scripts_pilot_vague1_dated_expiry_hint.py" \
    "${ROOT}/tests/test_scripts_pilot_vague1_sd_decision_hint.py" \
    "${ROOT}/tests/test_scripts_pilot_vague1_readonly_suite.py" \
    -q
else
  echo "== smoke corpus : ASSET_IA_CORPUS_ROOT absent (skip) =="
fi

echo "pilot_e15_verify_outillage: OK"