from datetime import datetime, timezone
from pathlib import Path

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance


def _store():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    return CoreKnowledge(gov)


def _base(**overrides):
    payload = dict(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix, toutes choses égales par ailleurs.",
        limits=None,
    )
    payload.update(overrides)
    return payload


def test_kc_01_canonical_key_unique_and_format():
    store = _store()
    stored = store.create_item(**_base())
    assert stored["canonical_key"] == "ck.demand.price_elasticity"
    assert stored["item_id"] == "ck.demand.price_elasticity"
    assert stored["status"] == "candidate"
    assert stored["title_en_is_translation"] is True
    try:
        store.create_item(**_base())
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "KC-01" in error.cause
    else:
        raise AssertionError("clé dupliquée acceptée")
    try:
        store.create_item(**_base(canonical_key="CK.Demand.Price"))
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "KC-01" in error.cause or "identifiant" in error.cause
    else:
        raise AssertionError("clé hors format acceptée")


def test_kc_02_type_and_nature_compatibility():
    store = _store()
    try:
        store.create_item(**_base(nature="observation"))
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "KC-02" in error.cause
    else:
        raise AssertionError("nature incompatible acceptée")


def test_kc_03_required_fields():
    store = _store()
    try:
        store.create_item(**_base(statement=""))
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "KC-03" in error.cause
    else:
        raise AssertionError("énoncé vide accepté")
    try:
        store.create_item(
            **_base(
                canonical_key="ck.system.no_bare_number",
                item_type="regle_operationnelle",
                title_fr="Pas de chiffre hors enveloppe",
                title_en="No figure outside an envelope",
                statement="Un agent ne cite jamais un chiffre hors enveloppe AQE.",
            )
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "KC-03" in error.cause
    else:
        raise AssertionError("règle sans limites acceptée")


def test_t_kn_02_empirical_result_without_scope_is_refused():
    store = _store()
    try:
        store.create_item(
            actor="investigation",
            canonical_key="ck.example.rate_hike_investment",
            item_type="resultat_empirique",
            nature="resultat",
            title_fr="Effet d'une hausse de taux",
            title_en="Effect of a rate hike",
            statement="Structure de test : aucun effet n'est affirmé.",
            limits="Périmètre manquant volontairement.",
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "KC-04" in error.cause
    else:
        raise AssertionError("K06 sans portée accepté")
    # KP-02 : portée obligatoire (pays, période, juridiction).


def test_wave1_types_are_created_as_candidates():
    store = _store()
    definition = store.create_item(**_base())
    assert definition["validation_level"] == "leger"
    assert definition["canonical_language"] == "fr"
    assert definition["aliases"]["en"][0]["kind"] == "traduction"
    store.create_item(
        **_base(
            canonical_key="ck.valuation.growing_perpetuity",
            item_type="formule",
            title_fr="Perpétuité croissante",
            title_en="Growing perpetuity",
            statement="Valeur d'un flux croissant à un taux constant au-delà d'un horizon, sous les conventions de la fiche.",
            limits="Taux de croissance inférieur au taux d'actualisation ; hors de cette convention la formule ne s'applique pas.",
        )
    )
    dated = store.create_item(
        **_base(
            canonical_key="ck.antitrust.hhi_thresholds_us",
            item_type="parametre_date",
            title_fr="Seuils HHI (États-Unis) — fixture",
            title_en="HHI thresholds (United States) — fixture",
            statement="Constante de fixture : aucune valeur réglementaire n'est affirmée ici.",
            limits="Fixture de test ; juridiction à relire sur le texte officiel.",
            scope={"jurisdiction": "US-fixture"},
            expires_on="2027-01-26",
        )
    )
    assert dated["validation_level"] == "critique"
    assert dated["status"] == "candidate"
    # KP-09 : vague 1 en candidate, pas validated par import.


def test_type_outside_wave1_is_refused():
    store = _store()
    try:
        store.create_item(
            **_base(
                canonical_key="ck.theory.fisher_equation",
                item_type="relation_theorique",
                title_fr="Équation de Fisher",
                title_en="Fisher equation",
                statement="Relation théorique de fixture.",
                limits="Hors vague 1.",
            )
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("type hors vague 1 accepté")


def test_agent_cannot_set_validated():
    store = _store()
    try:
        store.create_item(**_base(status="validated"))
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "KC-17" in error.cause
    else:
        raise AssertionError("validated posé à la création")
    # KP-01 : pas de validated sans décision humaine.


def test_knowledge_sql_has_thirteen_types_reviewer_and_no_vector():
    sql = Path("akb/migrations/0015_ck_core.sql").read_text(encoding="utf-8")
    for item_type in (
        "definition",
        "methode",
        "formule",
        "limite",
        "parametre_date",
        "regle_operationnelle",
        "resultat_empirique",
    ):
        assert f"'{item_type}'" in sql
    assert "reviewer" in sql
    assert "reviewer_not_proposer" in sql
    # GV-06 / KP-05 : le relecteur n'est pas le producteur.
    assert "vector(" not in sql
    assert "enable row level security" in sql
