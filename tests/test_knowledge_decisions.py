from pathlib import Path

from asset_ia.ids import module_of, require_id

ADR = Path("docs/decisions/ADR-0016-core-knowledge-vocabulaires.md")
ADR_LANG = Path("docs/decisions/ADR-0007-langue-canonique.md")
ADR_ROLES = Path("docs/decisions/ADR-0005-roles-humains.md")


def test_adr_0016_names_thirteen_types_two_axes_and_statuses():
    text = ADR.read_text(encoding="utf-8")
    for code in (
        "K01",
        "K02",
        "K03",
        "K04",
        "K05",
        "K06",
        "K07",
        "K08",
        "K09",
        "K10",
        "K11",
        "K12",
        "K13",
    ):
        assert code in text
    for item_type in (
        "definition",
        "relation_theorique",
        "methode",
        "formule",
        "limite",
        "resultat_empirique",
        "synthese",
        "parametre_date",
        "regle_operationnelle",
        "composant",
        "sectoriel",
        "comportemental_asset_play",
        "hypothese",
    ):
        assert f"`{item_type}`" in text
    assert "a passé la validation de son niveau, dans son périmètre" in text
    assert "vrai partout" in text
    assert "vague 1" in text.lower() or "Vague 1" in text
    for wave in (
        "definition",
        "methode",
        "formule",
        "limite",
        "parametre_date",
        "regle_operationnelle",
    ):
        assert f"`{wave}`" in text
    assert "ck.demand.price_elasticity" in text
    assert "sans pourcentage" in text


def test_canonical_key_is_english():
    key = "ck.demand.price_elasticity"
    assert require_id(key, "ck.") == key
    assert module_of(key) == "knowledge"


def test_adr_0007_french_text_english_keys():
    text = ADR_LANG.read_text(encoding="utf-8")
    assert "français" in text.lower()
    assert "anglais" in text.lower()
    assert "traduction" in text
    assert "ck.demand.price_elasticity" in text


def test_adr_0005_porteur_seul_reviewer_in_schema():
    text = ADR_ROLES.read_text(encoding="utf-8")
    assert "porteur seul" in text.lower() or "le porteur seul" in text.lower()
    assert "reviewer" in text
    assert "ck_reviews" in text
