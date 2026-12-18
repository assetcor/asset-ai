#!/usr/bin/env bash
# Rappel lecture seule : attention pilote + doc priorités humaines.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

DOC_LINES="$(
  python3 "${ROOT}/scripts/pilot_operator_dashboard.py" | python3 -c "
import json, sys
od = json.load(sys.stdin)['operator_docs']
print(od['prochaines_actions_humaines'])
print(od.get('fin_session_agent', ''))
"
)"

bash "${ROOT}/scripts/pilot_operator_dashboard.sh" 2>&1
while IFS= read -r line; do
  [[ -z "$line" ]] && continue
  if [[ "$line" == docs/produit/pilot-fin-session* ]]; then
    echo "pilot_prochaines_actions: fin_session=${line}"
  else
    echo "pilot_prochaines_actions: doc=${line}"
  fi
done <<<"$DOC_LINES"