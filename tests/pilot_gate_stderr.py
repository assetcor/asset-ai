"""Parse stderr pilot_e15_gate --require-human-clear (hint texte + JSON gate_blocker)."""

from __future__ import annotations

import json


def gate_blocker_from_stderr(stderr: str) -> dict:
    json_lines = [line for line in stderr.splitlines() if line.startswith("{")]
    if not json_lines:
        raise AssertionError("stderr gate sans JSON gate_blocker")
    return json.loads(json_lines[-1])