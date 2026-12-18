from datetime import date
from pathlib import Path

from asset_ia.akb.library.interface import dispatch
from asset_ia.akb.library.search import search
from asset_ia.akb.library.studies import create_study, set_study_status
from asset_ia.akb.library.surveillance import (
    RETRACTION_UPDATES,
    apply_retraction_alert,
    report_source_health,
    source_states,
)
from asset_ia.clock import iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from test_library_studies import _envelope, _library, _payload, _seed_doc


def _study(lib, stored, passage_id):
    return create_study(
        lib,
        actor="investigation",
        **_payload(
            stored,
            passage_id,
            envelopes=[_envelope(stored["document_id"])],
            results={"value": "1.5", "unit": "%"},
        ),
    )


def _alert_payload(document_id, *, update_kind="retractation"):
    return {
        "document_id": document_id,
        "update_kind": update_kind,
        "alert_source": "crossref",
        "note": "alerte de retractation",
    }


def _message(lib, payload, sender="surveillance"):
    now = lib.governance.clock.now()
    return build_message(
        message_type="library.retraction.alert",
        message_id=new_object_id("msg-", now=now),
        task_id="task-202611170001",
        sent_at=iso_utc(now),
        sender=sender,
        payload=payload,
    )


def test_t_lb_07_retracted_article_reopens_using_studies(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    study = _study(lib, stored, passage_id)
    set_study_status(lib, study["study_id"], actor="investigation", status="terminee")
    reply = dispatch(lib, _message(lib, _alert_payload(stored["document_id"])))
    assert reply["payload"]["accepted"] is True
    assert lib.documents[stored["document_id"]]["retraction_status"] == "retractation"
    assert lib.studies[study["study_id"]]["validation_status"] == "revisee"
    found = search(
        lib,
        {
            "text": "taux directeurs",
            "filters": {
                "verification_status": ["importe_non_verifie"],
                "exclude_retracted": True,
            },
            "mode": "fts",
            "k": 5,
        },
    )
    assert found["results"] == []


def test_validated_study_is_reopened_on_retraction(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    passage_id = lib.documents[stored["document_id"]]["passages"][0]
    study = _study(lib, stored, passage_id)
    set_study_status(lib, study["study_id"], actor="investigation", status="terminee")
    set_study_status(
        lib, study["study_id"], actor="investigation", status="en_attente_validation"
    )
    set_study_status(lib, study["study_id"], actor="validation", status="validee")
    apply_retraction_alert(
        lib,
        actor="surveillance",
        **_alert_payload(stored["document_id"]),
    )
    assert lib.studies[study["study_id"]]["validation_status"] == "revisee"


def test_investigation_cannot_send_retraction_alert(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    try:
        dispatch(
            lib,
            _message(lib, _alert_payload(stored["document_id"]), sender="investigation"),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("investigation a envoyé une alerte de rétractation")


def test_unknown_update_kind_is_refused(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    try:
        apply_retraction_alert(
            lib,
            actor="surveillance",
            document_id=stored["document_id"],
            update_kind="invente",
            alert_source="crossref",
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("nature d'alerte inconnue acceptée")


def test_new_document_version_keeps_previous(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    old_id = stored["current_version_id"]
    old_text = lib.versions[old_id]["text"]
    updated = lib.add_document_version(
        stored["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    assert updated["current_version_id"] != old_id
    assert lib.versions[old_id]["text"] == old_text
    assert lib.versions[updated["current_version_id"]]["version_label"] == "v2"


def test_source_health_is_recorded(tmp_path):
    lib = _library(tmp_path)
    report_source_health(
        lib, actor="surveillance", source_id="crossref", health_status="degrade"
    )
    crossref = next(item for item in source_states(lib) if item["source_id"] == "crossref")
    assert crossref["health_status"] == "degrade"


def test_surveillance_sql_constrains_retraction_status():
    sql = Path("akb/migrations/0011_ar_surveillance.sql").read_text(encoding="utf-8")
    for value in RETRACTION_UPDATES | {"aucune_alerte"}:
        assert f"'{value}'" in sql
    assert "alter table ar.documents" in sql
