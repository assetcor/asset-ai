import os
import subprocess
import sys
from pathlib import Path

from asset_ia.product.pilot_e15_status import human_blockers_remaining

REPO_ROOT = Path(__file__).resolve().parents[1]
GATE = REPO_ROOT / "scripts" / "pilot_e15_gate.py"


def test_human_blockers_when_dated_not_ready():
    dated = {"import_ready": False}
    review = {"in_review_count": 0, "stale_item_ids": []}
    assert human_blockers_remaining(dated_fiche=dated, review=review) is True


def test_human_blockers_when_in_review_nonzero():
    dated = {"import_ready": True}
    review = {"in_review_count": 2, "stale_item_ids": []}
    assert human_blockers_remaining(dated_fiche=dated, review=review) is True


def test_human_blockers_clear_when_dated_ready_and_no_review():
    dated = {"import_ready": True}
    review = {"in_review_count": 0, "stale_item_ids": []}
    assert human_blockers_remaining(dated_fiche=dated, review=review) is False


def test_pilot_e15_gate_requires_corpus_root():
    env = {key: value for key, value in os.environ.items() if key != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        [sys.executable, str(GATE)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2