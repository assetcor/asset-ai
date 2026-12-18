"""E2E — build bundle = stdout checks_run (même corpus)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_hicp_checks_bundle import (
    build_pilot_hicp_checks_bundle,
    parse_pilot_hicp_checks_stdout,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
RUN = REPO_ROOT / "scripts" / "pilot_hicp_checks_run.py"
BUNDLE_CLI = REPO_ROOT / "scripts" / "pilot_hicp_checks_bundle.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_build_matches_checks_run_stdout(deposited_corpus):
    built = build_pilot_hicp_checks_bundle(deposited_corpus)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(RUN)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    parsed = parse_pilot_hicp_checks_stdout(result.stdout)
    assert built == parsed


def test_combined_cli_matches_build(deposited_corpus):
    built = build_pilot_hicp_checks_bundle(deposited_corpus)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(BUNDLE_CLI), "--combined"],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    combined = json.loads(result.stdout)
    validate("pilot_hicp_checks_bundle.v1.json", combined)
    assert combined == built