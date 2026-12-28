#!/usr/bin/env bash
# Installe les agents launchd option A (macOS). Idempotent : bootout puis bootstrap.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

LA="${HOME}/Library/LaunchAgents"
mkdir -p "${LA}"

write_plist() {
  local label="$1"
  local mode="$2"
  local out="${LA}/${label}.plist"
  cat >"${out}" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>Label</key>
	<string>${label}</string>
	<key>WorkingDirectory</key>
	<string>${ROOT}</string>
	<key>EnvironmentVariables</key>
	<dict>
		<key>PYTHONPATH</key>
		<string>${ROOT}/src</string>
		<key>ASSET_IA_CORPUS_ROOT</key>
		<string>${ASSET_IA_CORPUS_ROOT}</string>
	</dict>
	<key>ProgramArguments</key>
	<array>
		<string>/bin/bash</string>
		<string>${ROOT}/scripts/pilot_option_a_surveillance.sh</string>
		<string>${mode}</string>
	</array>
PLIST
  if [[ "${mode}" == "--quick" ]]; then
    cat >>"${out}" <<PLIST
	<key>StartCalendarInterval</key>
	<dict>
		<key>Hour</key>
		<integer>8</integer>
		<key>Minute</key>
		<integer>0</integer>
	</dict>
	<key>StandardOutPath</key>
	<string>${HOME}/Library/Logs/pilot-option-a-quick.log</string>
	<key>StandardErrorPath</key>
	<string>${HOME}/Library/Logs/pilot-option-a-quick.log</string>
PLIST
  else
    cat >>"${out}" <<PLIST
	<key>StartCalendarInterval</key>
	<dict>
		<key>Weekday</key>
		<integer>1</integer>
		<key>Hour</key>
		<integer>9</integer>
		<key>Minute</key>
		<integer>0</integer>
	</dict>
	<key>StandardOutPath</key>
	<string>${HOME}/Library/Logs/pilot-option-a-weekly.log</string>
	<key>StandardErrorPath</key>
	<string>${HOME}/Library/Logs/pilot-option-a-weekly.log</string>
PLIST
  fi
  echo "</dict>" >>"${out}"
  echo "</plist>" >>"${out}"
}

for label in com.asset-ia.pilot-option-a-quick com.asset-ia.pilot-option-a-weekly; do
  launchctl bootout "gui/$(id -u)" "${LA}/${label}.plist" 2>/dev/null || true
done

write_plist com.asset-ia.pilot-option-a-quick --quick
write_plist com.asset-ia.pilot-option-a-weekly --weekly

launchctl bootstrap "gui/$(id -u)" "${LA}/com.asset-ia.pilot-option-a-quick.plist"
launchctl bootstrap "gui/$(id -u)" "${LA}/com.asset-ia.pilot-option-a-weekly.plist"

echo "pilot_option_a_install_launchd: OK"
echo "  quick  : ${LA}/com.asset-ia.pilot-option-a-quick.plist"
echo "  weekly : ${LA}/com.asset-ia.pilot-option-a-weekly.plist"
echo "Test manuel : launchctl kickstart -k gui/\$(id -u)/com.asset-ia.pilot-option-a-quick"