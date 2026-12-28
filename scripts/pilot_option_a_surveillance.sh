#!/usr/bin/env bash
# Surveillance pilote IPCH — option A (brouillon jusqu'au cycle 19/01/2027).
# Remplace les enchaînements manuels hint + prochaines + readonly.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

MODE="weekly"
WITH_RELEASE=0

usage() {
  echo "Usage: $0 [--quick | --weekly | --full] [--install-cron]" >&2
  echo "  quick   : dated hint + prochaines (~1 min)" >&2
  echo "  weekly  : readonly suite + hint + prochaines + preflight résumé (~6 min, défaut)" >&2
  echo "  full    : weekly + pilot_release_check (~10 min)" >&2
  echo "  --install-cron : affiche des lignes crontab suggérées (ne modifie pas crontab)" >&2
  exit 2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --quick) MODE="quick"; shift ;;
    --weekly) MODE="weekly"; shift ;;
    --full) MODE="full"; WITH_RELEASE=1; shift ;;
    --install-cron) MODE="install-cron"; shift ;;
    -h|--help) usage ;;
    *) echo "option inconnue: $1" >&2; usage ;;
  esac
done

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

if [[ "${MODE}" == "install-cron" ]]; then
  CORPUS="${ASSET_IA_CORPUS_ROOT:-~/Documents/asset-ia-corpus}"
  HOME_DIR="${HOME}"
  cat <<EOF
# Pilote IPCH option A — planification locale (macOS recommandé : launchd)

## launchd (copier, remplacer REPO_ROOT / CORPUS_ROOT / HOME dans les plist exemples)

  sed -e 's|REPO_ROOT|${ROOT}|g' \\
      -e 's|CORPUS_ROOT|${CORPUS}|g' \\
      -e 's|HOME|${HOME_DIR}|g' \\
    scripts/com.asset-ia.pilot-option-a-quick.plist.example \\
    > ~/Library/LaunchAgents/com.asset-ia.pilot-option-a-quick.plist

  sed -e 's|REPO_ROOT|${ROOT}|g' \\
      -e 's|CORPUS_ROOT|${CORPUS}|g' \\
      -e 's|HOME|${HOME_DIR}|g' \\
    scripts/com.asset-ia.pilot-option-a-weekly.plist.example \\
    > ~/Library/LaunchAgents/com.asset-ia.pilot-option-a-weekly.plist

  launchctl bootstrap "gui/\$(id -u)" ~/Library/LaunchAgents/com.asset-ia.pilot-option-a-quick.plist
  launchctl bootstrap "gui/\$(id -u)" ~/Library/LaunchAgents/com.asset-ia.pilot-option-a-weekly.plist

Logs : ~/Library/Logs/pilot-option-a-quick.log , pilot-option-a-weekly.log

## crontab (alternative)

# 0 8 * * * cd ${ROOT} && export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=${CORPUS} && bash scripts/pilot_option_a_surveillance.sh --quick >> ~/Library/Logs/pilot-option-a-quick.log 2>&1
# 0 9 * * 1 cd ${ROOT} && export PYTHONPATH=src ASSET_IA_CORPUS_ROOT=${CORPUS} && bash scripts/pilot_option_a_surveillance.sh --weekly >> ~/Library/Logs/pilot-option-a-weekly.log 2>&1

## manuel avant merge

# bash scripts/pilot_option_a_surveillance.sh --full
EOF
  exit 0
fi

ALERT=0

run_hint() {
  echo "== dated expiry =="
  local hint_json
  hint_json="$(mktemp -t pilot-option-a-hint.XXXXXX.json)"
  trap 'rm -f "${hint_json}"' RETURN
  python3 "${ROOT}/scripts/pilot_vague1_dated_expiry_hint.py" >"${hint_json}"
  python3 -c "
import json, sys
p = json.load(open(sys.argv[1]))
print('expires_on', p.get('expires_on'), 'days', p.get('days_until_expires_on'), 'severity', p.get('severity'))
sev = p.get('severity')
if sev in ('alert', 'past_due', 'missing'):
    sys.exit(1)
" "${hint_json}" || ALERT=1
}

run_prochaines() {
  echo "== priorités =="
  bash "${ROOT}/scripts/pilot_prochaines_actions.sh"
}

run_readonly() {
  echo "== readonly =="
  bash "${ROOT}/scripts/pilot_ipch_readonly_suite.sh"
}

run_preflight_summary() {
  echo "== preflight KC =="
  python3 "${ROOT}/scripts/pilot_vague1_publication_preflight.py" | python3 -c "
import json, sys
p = json.load(sys.stdin)
print('kc_validated', p.get('kc_validated_count'), 'publishable', p.get('publishable'), 'blockers', p.get('blockers'))
if p.get('blockers'):
    sys.exit(1)
if p.get('kc_validated_count') != 6:
    print('WARN: kc_validated_count attendu 6 en option A post-campagne', file=sys.stderr)
"
}

case "${MODE}" in
  quick)
    run_hint
    run_prochaines
    ;;
  weekly)
    run_readonly
    run_hint
    run_prochaines
    run_preflight_summary || ALERT=1
    ;;
  full)
    run_readonly
    run_hint
    run_prochaines
    run_preflight_summary || ALERT=1
    echo "== release check =="
    bash "${ROOT}/scripts/pilot_release_check.sh"
    ;;
esac

if [[ "${ALERT}" -ne 0 ]]; then
  echo "pilot_option_a_surveillance: ALERT (dated ou preflight)" >&2
  exit 1
fi
echo "pilot_option_a_surveillance: OK (${MODE})"