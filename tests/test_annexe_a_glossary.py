"""Annexe A — glossaire du guide maître. Termes du Word, sans ajout."""

from asset_ia.contracts import load_json, repo_root

GUIDE = repo_root() / "docs" / "specs" / "00_guide_maitre_annexes.md"


def test_annexe_a_has_twenty_nine_word_terms():
    catalog = load_json("glossary_annexe_a.v1.json")
    terms = catalog["terms"]
    assert len(terms) == 29
    assert catalog["source"] == "docs/specs/00_guide_maitre_annexes.md"
    text = GUIDE.read_text(encoding="utf-8")
    chunk = text.split("Annexe A — Glossaire", 1)[1].split("Annexe B", 1)[0]
    seen = []
    for row in terms:
        assert row["term"] not in seen
        seen.append(row["term"])
        assert row["term"] in chunk, row["term"]
        assert row["definition"] in chunk, row["term"]
