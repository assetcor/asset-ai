"""Champ code E-15 aligné sur la dernière mesure pytest documentée."""

from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ECARTS = REPO / "docs" / "specs" / "ecarts.json"


def test_ecarts_e15_code_documents_vague1_and_suite():
    data = json.loads(ECARTS.read_text(encoding="utf-8"))
    row = next(item for item in data["gaps"] if item["id"] == "E-15")
    code = row["code"]
    assert "vague1" in code
    assert "1051 pass / 18 skip" in code
    assert "journal 6/6" in code
    assert "levée outillage E-15" in code
    assert row["treatment"] == "code_aligne"