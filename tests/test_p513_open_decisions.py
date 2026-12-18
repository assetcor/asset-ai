"""P5.13 — inventaire des décisions d'intégration. Pas de clôture."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRE = ROOT / "docs" / "specs" / "registre-v.json"
DECISIONS = ROOT / "docs" / "decisions"

# Guide 5.13 — cinq refs. Statuts figés : aucun n'est refermé ici.
P513 = {
    "V-AR-02": "tranche",
    "V-AR-04": "traite",
    "V-AR-06": "tranche",
    "V-AR-07": "tranche",
    "V-AR-08": "tranche",
}

# V-AR hors tableau 5.13, rappelés sans changement.
RELATED = {
    "V-AR-01": "partiel",
    "V-AR-03": "partiel",
    "V-AR-05": "tranche",
    "V-AR-09": "partiel",
}

SIGNED_ADR_PREFIXES = (
    "ADR-0003",
    "ADR-0006",
    "ADR-0008",
    "ADR-0013",
    "ADR-0015",
)


def _points():
    payload = json.loads(REGISTRE.read_text(encoding="utf-8"))
    return {item["id"]: item for item in payload["points"]}


def test_p513_five_refs_keep_registry_status():
    points = _points()
    for ref, status in P513.items():
        item = points[ref]
        assert item["status"] == status, ref
        if status in {"ouvert", "partiel"}:
            assert item.get("question"), ref
        if status in {"tranche", "traite"}:
            assert item.get("source"), ref


def test_p513_related_v_ar_unchanged():
    points = _points()
    for ref, status in RELATED.items():
        assert points[ref]["status"] == status, ref


def test_p513_signed_adrs_now_have_files():
    names = [path.name for path in DECISIONS.glob("ADR-*.md")]
    for prefix in SIGNED_ADR_PREFIXES:
        assert any(name.startswith(prefix) for name in names), prefix


def test_p513_report_lists_open_questions():
    text = (ROOT / "docs" / "rapports" / "P5.13.md").read_text(encoding="utf-8")
    assert "sans clôture" in text
    assert "V-AR-02" in text
    assert "V-AR-08" in text
    assert "ADR-0003" in text
    assert "ADR-0013" in text
