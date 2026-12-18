import json

import pytest

from tests.pilot_gate_stderr import gate_blocker_from_stderr


def test_gate_blocker_from_stderr_takes_last_json_line():
    payload = {"progress": {"human_blockers_remaining": True}, "next_action": {"remaining_count": 1}}
    stderr = f"E-15: action humaine requise\noperator_hint: hint text\n{json.dumps(payload)}"
    assert gate_blocker_from_stderr(stderr) == payload


def test_gate_blocker_from_stderr_raises_without_json():
    with pytest.raises(AssertionError):
        gate_blocker_from_stderr("no json here\n")