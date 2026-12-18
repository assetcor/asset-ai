"""E2E — review_six.sh dry-run (bundle + six verify) sur corpus déposé."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_progress import e15_progress
from asset_ia.product.pilot_e15_status import (
    DATED_FICHE_PARCOURS_SKIP_REASON,
    dated_fiche_parcours_ready,
)

from tests.e2e.pilot_deposited_helpers import PILOT_POST_E15_JOURNAL_LINES

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_review_six.sh"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


@pytest.mark.use_product_dated_decision
@pytest.mark.skipif(
    not dated_fiche_parcours_ready(),
    reason=DATED_FICHE_PARCOURS_SKIP_REASON,
)
def test_review_six_dry_run_on_deposited(deposited_corpus):
    if e15_progress(deposited_corpus)["review_decisions_pending"] == 0:
        journal = deposited_corpus / "notes" / "pilot_review_journal.jsonl"
        assert journal.is_file()
        assert sum(1 for _ in journal.open(encoding="utf-8")) == PILOT_POST_E15_JOURNAL_LINES
        pytest.skip("file under_review vide — journal E-15 déjà rejoué")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    env.pop("PILOT_E15_I_CONFIRM_JOURNAL_APPEND", None)
    result = subprocess.run(
        ["bash", str(SCRIPT), "2026121098"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "dry-run bundle OK" in result.stdout
    assert "six dry-run OK" in result.stdout
    journal = deposited_corpus / "notes" / "pilot_review_journal.jsonl"
    assert not journal.is_file()