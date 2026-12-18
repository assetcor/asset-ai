#!/usr/bin/env bash
# Lecture seule : chaîne vague 1 / KC-06 sur corpus déposé.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

python3 "${ROOT}/scripts/pilot_vague1_priorities.py" > /dev/null
python3 "${ROOT}/scripts/pilot_kc06_coverage.py" > /dev/null
python3 "${ROOT}/scripts/pilot_hicp_reverify_deposited_sd.py" > /dev/null
python3 "${ROOT}/scripts/pilot_dated_parametre_status.py" > /dev/null
python3 "${ROOT}/scripts/pilot_vague1_operator_snapshot.py" | python3 -c '
import json, sys
s = json.load(sys.stdin)
tags = s.get("human_attention") or []
if tags:
    print(
        "pilot_vague1_smoke: human_attention " + " ".join(tags),
        file=sys.stderr,
    )
d = s.get("dated_expiry") or {}
if d.get("severity") in ("alert", "past_due"):
    print(
        "pilot_vague1_smoke: expires_on="
        + str(d.get("expires_on"))
        + " jours="
        + str(d.get("days_until_expires_on"))
        + " (UTC)",
        file=sys.stderr,
    )
sd = s.get("sd_decision") or {}
if sd.get("status") == "decision_pending":
    print(
        "pilot_vague1_smoke: SD "
        + str(sd.get("adr_id"))
        + " ecarts="
        + str(sd.get("transcription_gap_count")),
        file=sys.stderr,
    )
'
echo "pilot_vague1_smoke: OK"