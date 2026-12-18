"""Fixtures checklist pilote valides par schéma."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from asset_ia.contracts import validate

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    "name",
    [
        "pilot_checklist_complements_contribution_worksheet.json",
        "pilot_checklist_complements_generic_worksheet.json",
        "pilot_checklist_complements_definition_worksheet.json",
    ],
)
def test_worksheet_checklist_validates(name: str):
    validate("pilot_review_checklist.v1.json", _load(name))