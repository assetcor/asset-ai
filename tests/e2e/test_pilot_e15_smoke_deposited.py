"""E2E — pilot_e15_smoke.sh sur corpus déposé (technique OK, E-15 ouvert attendu)."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

REPO_ROOT = Path(__file__).resolve().parents[2]
SMOKE = REPO_ROOT / "scripts" / "pilot_e15_smoke.sh"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_pilot_e15_smoke_on_deposited(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        ["bash", str(SMOKE)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "E-15 parcours_ready:" in result.stdout
    assert "E-15 phase:" in result.stdout
    if not dated_fiche_parcours_ready():
        assert "dated_fiche" in result.stdout
    assert "E-15 hint:" in result.stdout
    if not dated_fiche_parcours_ready():
        assert "dated_parametre_ipch" in result.stdout
    assert "action humaine" in result.stdout or "aucun blocker" in result.stdout
    if dated_fiche_parcours_ready():
        assert "parcours_ready: yes" in result.stdout
    else:
        assert "parcours_ready: no" in result.stdout