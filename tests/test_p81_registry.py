"""Partie 8.1 — 52 points à vérifier. Aucun ouvert n'est refermé par une hypothèse."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "docs" / "specs"
REGISTRE = SPECS / "registre-v.json"
GUIDE = SPECS / "00_guide_maitre_p8.md"

OPEN = {"ouvert", "partiel", "introuvable"}


def _guide_ids() -> list:
    text = GUIDE.read_text(encoding="utf-8")
    chunk = text.split("8.1 Points à vérifier", 1)[1].split("8.2 Index des pièges", 1)[0]
    return re.findall(r"^(V-(?:LB-|KN-|GV-|AR-)?\d{2})$", chunk, re.M)


def test_guide_8_1_has_fifty_two_refs_matching_the_registry():
    ids = _guide_ids()
    payload = json.loads(REGISTRE.read_text(encoding="utf-8"))
    assert len(ids) == 52
    assert len(set(ids)) == 52
    assert [item["id"] for item in payload["points"]] == ids


def test_open_points_keep_a_question_and_are_not_silently_closed():
    payload = json.loads(REGISTRE.read_text(encoding="utf-8"))
    for item in payload["points"]:
        if item["status"] in OPEN:
            assert item.get("question"), item["id"]
            assert "hypothèse" not in (item.get("source") or "").lower()
        if item["status"] in {"tranche", "traite"}:
            assert item.get("source"), item["id"]
        assert item.get("blocks"), item["id"]
