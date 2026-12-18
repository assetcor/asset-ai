import os
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_hicp_checks.sh"


def test_pilot_hicp_checks_requires_corpus_root(tmp_path: Path):
    env = {key: value for key, value in os.environ.items() if key != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT requis" in result.stderr


def test_pilot_hicp_checks_rejects_missing_corpus_dir(tmp_path: Path):
    missing = tmp_path / "absent"
    env = {**os.environ, "PYTHONPATH": str(REPO_ROOT / "src")}
    env["ASSET_IA_CORPUS_ROOT"] = str(missing)
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "corpus pilote illisible" in result.stderr