"""Partie 8.3 — décisions dans l'ordre. Signatures du 18 novembre 2026."""

import re

from asset_ia.contracts import load_json, repo_root


GUIDE_ORDER = [f"{n:04d}" for n in range(1, 16)]
UNSIGNED = ()
EXTRAS = ("0016", "0017", "0018", "0019", "0020")
SIGNED = (
    "0001",
    "0002",
    "0003",
    "0004",
    "0005",
    "0006",
    "0007",
    "0008",
    "0009",
    "0010",
    "0011",
    "0012",
    "0013",
    "0015",
    "0016",
    "0017",
    "0018",
    "0019",
    "0020",
)


def test_guide_8_3_lists_fifteen_adrs_in_order():
    text = (repo_root() / "docs" / "specs" / "00_guide_maitre_p8.md").read_text(encoding="utf-8")
    chunk = text.split("8.3 Décisions à prendre", 1)[1]
    word_ids = re.findall(r"^(0\d{3})$", chunk, re.M)
    catalog = load_json("adr_order_8_3.v1.json")
    assert word_ids == GUIDE_ORDER
    assert [item["id"] for item in catalog["guide"]] == GUIDE_ORDER
    assert catalog["unsigned"] == list(UNSIGNED)
    assert catalog["extras"] == list(EXTRAS)
    for item in catalog["guide"]:
        if item["status"] == "ouvert":
            assert "file" not in item or not item.get("file")
        if item["status"] in {"tranche", "remplace"}:
            assert item.get("file")


def test_signed_adrs_have_decision_files():
    folder = repo_root() / "docs" / "decisions"
    names = [path.name for path in folder.glob("ADR-*.md")]
    for number in SIGNED:
        assert any(name.startswith(f"ADR-{number}") for name in names), number
    assert any(name.startswith("ADR-0014") for name in names)
    assert (folder / "ADR-0003-langage-aqe.md").is_file()
