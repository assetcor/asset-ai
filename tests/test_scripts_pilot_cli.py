import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"


def test_pilot_review_decision_cli_rejects_invalid_checklist(tmp_path: Path):
    bad = tmp_path / "bad_checklist.json"
    bad.write_text(json.dumps({"provenance": True}), encoding="utf-8")
    env = {**dict(__import__("os").environ), "PYTHONPATH": str(SRC)}
    env["ASSET_IA_CORPUS_ROOT"] = str(tmp_path)
    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "pilot_review_decision.py"),
            "--item-id",
            "ck.inflation.contribution_to_hicp",
            "--decision",
            "rejeter",
            "--task-id",
            "task-202611251702",
            "--checklist",
            str(bad),
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0