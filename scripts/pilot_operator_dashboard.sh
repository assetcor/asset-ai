#!/usr/bin/env bash
# Lecture seule : résumé stderr E-15 + vague 1.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${ROOT}/src${PYTHONPATH:+:${PYTHONPATH}}"

if [[ -z "${ASSET_IA_CORPUS_ROOT:-}" ]]; then
  echo "ASSET_IA_CORPUS_ROOT requis" >&2
  exit 2
fi

python3 "${ROOT}/scripts/pilot_operator_dashboard.py" | python3 -c '
import json, sys
d = json.load(sys.stdin)
print("pilot_operator_dashboard: phase=" + str(d["e15"]["phase"]), file=sys.stderr)
e15_act = (d.get("e15") or {}).get("next_action") or {}
e15_row = e15_act.get("action") or {}
if e15_row.get("item_id"):
    print(
        "pilot_operator_dashboard: e15_next "
        + str(e15_row.get("kind"))
        + " "
        + str(e15_row.get("item_id")),
        file=sys.stderr,
    )
tags = d.get("dashboard_attention") or []
if tags:
    print("pilot_operator_dashboard: attention " + " ".join(tags), file=sys.stderr)
s52 = (d.get("vague1") or {}).get("corpus_checklists_s52") or {}
if s52:
    print(
        "pilot_operator_dashboard: corpus_checklists_s52 "
        + "present="
        + str(s52.get("all_present"))
        + " all_true="
        + str(s52.get("all_all_true")),
        file=sys.stderr,
    )
na = (d.get("vague1") or {}).get("next_action") or {}
act = na.get("action") or {}
if act.get("canonical_key"):
    print(
        "pilot_operator_dashboard: vague1_next order="
        + str(act.get("order"))
        + " "
        + str(act.get("canonical_key")),
        file=sys.stderr,
    )
head = d.get("review_queue_head") or {}
if head.get("aligned"):
    print(
        "pilot_operator_dashboard: review_queue_head aligned "
        + str(head.get("vague1_canonical_key")),
        file=sys.stderr,
    )
print("pilot_operator_dashboard: OK")
'