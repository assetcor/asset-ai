import json
import os
import subprocess
import sys
from pathlib import Path

from asset_ia.contracts import validate

REPO_ROOT = Path(__file__).resolve().parents[1]
RUN = REPO_ROOT / "scripts" / "pilot_hicp_checks_run.py"


def test_pilot_hicp_checks_run_requires_corpus_root():
    env = {key: value for key, value in os.environ.items() if key != "ASSET_IA_CORPUS_ROOT"}
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    result = subprocess.run(
        [sys.executable, str(RUN)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "ASSET_IA_CORPUS_ROOT requis" in result.stderr


def test_e15_status_from_public_matches_fields_in_unit_test():
    from asset_ia.product.pilot_e15_status import e15_status_from_public

    public = {
        "in_review": ["ck.a", "ck.b"],
        "review_journal": {"line_count": 0},
        "review_journal_hints": {"stale_item_ids": [], "historical_item_ids": []},
        "screen_digests_aligned": True,
        "publishable": False,
    }
    block = e15_status_from_public(public)
    validate("pilot_e15_status.v1.json", block)
    assert block["review"]["in_review_count"] == 2
    from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

    assert block["dated_fiche"]["import_ready"] is dated_fiche_parcours_ready()