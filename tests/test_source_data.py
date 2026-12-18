from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.source_data.store import SourceData


START = datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)


def _gov():
    gov = Governance(Clock(START))
    gov.register_source(
        actor="orchestrator",
        source_id="fixture_macro",
        name="Fixture macro",
        provider_kind="donnees",
        tier=3,
        access_method="manuel",
        auth_required=False,
        key_ref=None,
        rate_limit_note="source de test locale ; pas d'HTTP ; pas de quota dans le code",
        license_class="interne",
        terms_checked_on=date(2026, 11, 17),
    )
    return gov


def _ingest_payload(**extra):
    payload = {
        "source_id": "fixture_macro",
        "series_ref": "TEST.GDP",
        "frequency": "Q",
        "unit": "index",
        "as_of": "2026-11-01T00:00:00Z",
        "observations": [
            {"period": "2026-01-01", "value": "100.0"},
            {"period": "2026-04-01", "value": None},
        ],
        "quality": {"gaps": ["2026-04-01"], "breaks": [], "treatments": []},
    }
    payload.update(extra)
    return payload


def _message(system, payload, sender="source_data"):
    return build_message(
        message_type="sourcedata.dataset.request",
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id=new_object_id("task-", now=system.clock.now()),
        sent_at="2026-11-17T21:00:00Z",
        sender=sender,
        payload=payload,
    )


def test_unit_is_mandatory():
    store = SourceData(_gov())
    try:
        store.ingest(actor="source_data", **_ingest_payload(unit=""))
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "unité" in error.cause.lower() or "unit" in error.cause.lower()
    else:
        raise AssertionError("série sans unité acceptée")


def test_http_fetch_is_refused():
    store = SourceData(_gov())
    payload = _ingest_payload()
    payload.pop("observations")
    try:
        store.ingest(actor="source_data", **payload)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "http" in error.cause.lower() or "non branch" in error.cause.lower()
    else:
        raise AssertionError("récupération HTTP acceptée")


def test_interpolation_is_refused():
    store = SourceData(_gov())
    try:
        store.ingest(
            actor="source_data",
            **_ingest_payload(quality={"gaps": [], "breaks": [], "treatments": ["interpolate"]}),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "reconstitu" in error.cause.lower() or "interpol" in error.cause.lower()
    else:
        raise AssertionError("série interpolée acceptée")


def test_snapshot_is_replayable_with_availability_date():
    store = SourceData(_gov())
    first = store.ingest(actor="source_data", **_ingest_payload())
    assert first["as_of"] == "2026-11-01T00:00:00Z"
    assert first["observations"][1]["value"] is None
    replayed = store.get_snapshot(first["snapshot_id"])
    assert replayed["content_hash"] == first["content_hash"]
    assert replayed["observations"] == first["observations"]
    assert replayed["dataset_id"].startswith("sdd-")
    assert first["source_id"] == "fixture_macro"


def test_loop_ingests_snapshot_without_http():
    system = AssetIA(Clock(START), source_data=SourceData(_gov()))
    reply = system.handle(_message(system, _ingest_payload()))
    assert reply["message_type"] == "sourcedata.dataset.result"
    assert reply["payload"]["accepted"] is True
    assert reply["payload"]["snapshot"]["content_hash"]


def test_sql_enables_rls():
    sql = Path("akb/migrations/0016_sd_core.sql").read_text(encoding="utf-8")
    assert "create table sd.datasets " in sql
    assert "create table sd.snapshots " in sql
    assert "alter table sd.datasets enable row level security;" in sql
    assert "alter table sd.snapshots force row level security;" in sql
