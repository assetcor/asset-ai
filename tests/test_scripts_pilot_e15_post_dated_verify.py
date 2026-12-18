"""CLI pilot_e15_post_dated_verify.sh — sans corpus (import_ready false)."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_post_dated_verify.sh"


@pytest.mark.skipif(
    dated_fiche_parcours_ready(),
    reason="produit avec expires_on : soft skip couvert par e2e post-dated",
)
def test_post_dated_verify_soft_skip_without_expires_on(tmp_path, monkeypatch):
    decision = tmp_path / "dated_decision.json"
    decision.write_text(
        json.dumps(
            {
                "canonical_key": DATED_KEY,
                "expires_on": None,
                "source": None,
                "recorded_at": None,
            }
        ),
        encoding="utf-8",
    )

    def _decision(**kwargs):
        from asset_ia.product.dated_parametre import load_dated_parametre_decision

        return load_dated_parametre_decision(path=decision)

    monkeypatch.setattr("asset_ia.product.dated_parametre.load_dated_parametre_decision", _decision)
    env = {
        **__import__("os").environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(tmp_path),
    }
    result = subprocess.run(
        ["bash", str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "non prête" in result.stdout