from pathlib import Path

from asset_ia.akb.library.interface import dispatch
from asset_ia.akb.library.relations import (
    DIVERGENCE_STATUSES,
    RELATION_TYPES,
    display_divergence,
    propose_relation,
    set_divergence_status,
    validate_relation,
)
from asset_ia.akb.library.studies import create_study
from asset_ia.clock import iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from test_library_studies import _envelope, _library, _payload, _seed_doc


def _envelope_value(document_id, value):
    envelope = _envelope(document_id)
    envelope["result"] = {"value": value, "unit": "%"}
    return envelope


def _study_with_value(lib, stored, passage_id, value):
    payload = _payload(
        stored,
        passage_id,
        envelopes=[_envelope_value(stored["document_id"], value)],
        results={"value": value, "unit": "%"},
    )
    return create_study(lib, actor="investigation", **payload)


def _propose_payload(from_id, to_id, passage_id, *, relation="contradicts"):
    payload = {
        "from_id": from_id,
        "to_id": to_id,
        "relation": relation,
        "note": "resultats opposes sur un perimetre comparable",
        "passages": [{"passage_id": passage_id, "quote": "effet des taux directeurs"}],
    }
    if relation in {"contradicts", "fails_to_replicate", "not_comparable"}:
        payload["question"] = "effet des taux directeurs"
        payload["causes"] = {
            "periode": "meme periode",
            "donnees": "echantillons distincts",
            "definitions": "",
            "methode": "specifications distinctes",
            "population": "",
        }
    return payload


def _message(lib, payload, sender="investigation"):
    now = lib.governance.clock.now()
    return build_message(
        message_type="library.relation.propose",
        message_id=new_object_id("msg-", now=now),
        task_id="task-202611170001",
        sent_at=iso_utc(now),
        sender=sender,
        payload=payload,
    )


def test_t_lb_13_two_contradictory_studies_keep_both_versions(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    first = _study_with_value(lib, stored, passage_id, "1.5")
    second = _study_with_value(lib, stored, passage_id, "3.0")
    reply = dispatch(
        lib,
        _message(
            lib,
            _propose_payload(first["study_id"], second["study_id"], passage_id),
        ),
    )
    assert reply["payload"]["accepted"] is True
    relation_id = reply["payload"]["object_id"]
    relation = lib.relations[relation_id]
    assert relation["human_validated"] is False
    assert relation["relation"] == "contradicts"
    shown = display_divergence(lib, relation["divergence_id"])
    assert shown["divergence"]["status"] == "ouverte"
    assert "methode" in shown["divergence"]["causes"]
    values = {item["results"]["value"] for item in shown["versions"]}
    assert values == {"1.5", "3.0"}
    assert len(shown["versions"]) == 2


def test_ck_lb_12_agent_cannot_validate_relation(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    first = _study_with_value(lib, stored, passage_id, "1.5")
    second = _study_with_value(lib, stored, passage_id, "3.0")
    stored_rel = propose_relation(
        lib,
        actor="investigation",
        **_propose_payload(first["study_id"], second["study_id"], passage_id),
    )
    try:
        validate_relation(lib, stored_rel["relation_id"], actor="investigation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-LB-12" in error.cause
    else:
        raise AssertionError("agent a validé sa propre relation")
    validate_relation(lib, stored_rel["relation_id"], actor="validation")
    assert lib.relations[stored_rel["relation_id"]]["human_validated"] is True


def test_investigation_cannot_close_divergence(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    first = _study_with_value(lib, stored, passage_id, "1.5")
    second = _study_with_value(lib, stored, passage_id, "3.0")
    stored_rel = propose_relation(
        lib,
        actor="investigation",
        **_propose_payload(first["study_id"], second["study_id"], passage_id),
    )
    try:
        set_divergence_status(
            lib,
            stored_rel["divergence_id"],
            actor="investigation",
            status="expliquee",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("agent a clos une divergence")
    set_divergence_status(
        lib,
        stored_rel["divergence_id"],
        actor="validation",
        status="non_resolue",
    )
    assert lib.divergences[stored_rel["divergence_id"]]["status"] == "non_resolue"


def test_contradiction_without_causes_is_refused(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    first = _study_with_value(lib, stored, passage_id, "1.5")
    second = _study_with_value(lib, stored, passage_id, "3.0")
    payload = _propose_payload(first["study_id"], second["study_id"], passage_id)
    payload.pop("causes")
    try:
        dispatch(lib, _message(lib, payload))
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("contradiction sans causes acceptée")


def test_relation_sql_enables_rls():
    sql = Path("akb/migrations/0010_ar_relations.sql").read_text(encoding="utf-8")
    assert "create table ar.relations " in sql
    assert "create table ar.divergences " in sql
    assert "alter table ar.relations enable row level security;" in sql
    assert "alter table ar.relations force row level security;" in sql
    assert "alter table ar.divergences enable row level security;" in sql
    assert "alter table ar.divergences force row level security;" in sql
    for name in RELATION_TYPES:
        assert f"'{name}'" in sql
    for status in DIVERGENCE_STATUSES:
        assert f"'{status}'" in sql
    assert "human_validated" in sql
