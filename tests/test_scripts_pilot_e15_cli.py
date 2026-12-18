import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
SMOKE = REPO_ROOT / "scripts" / "pilot_e15_smoke.sh"


def test_pilot_e15_smoke_requires_corpus_root():
    env = {key: value for key, value in os.environ.items() if key != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(SRC)
    result = subprocess.run(
        ["bash", str(SMOKE)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT requis" in result.stderr


_CLIS = (
    "pilot_e15_operator_snapshot.py",
    "pilot_hicp_checks_bundle.py",
    "pilot_e15_playbook_phase.py",
)


def test_pilot_e15_clis_require_corpus_root():
    env = {key: value for key, value in os.environ.items() if key != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(SRC)
    for name in _CLIS:
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / name)],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 2, name
        assert "ASSET_IA_CORPUS_ROOT requis" in result.stderr, name