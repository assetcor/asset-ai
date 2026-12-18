"""Partie 5.9 — millésime point-in-time et empreinte d'instantané vers l'AQE."""

from datetime import date, datetime, timezone

from asset_ia.aqe.engine import Engine
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.source_data.store import SourceData


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def _store():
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
        rate_limit_note="source de test locale ; pas d'HTTP",
        license_class="interne",
        terms_checked_on=date(2026, 11, 18),
    )
    return SourceData(gov)


def _payload(**extra):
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


def test_identical_ingest_returns_the_same_snapshot():
    store = _store()
    first = store.ingest(actor="source_data", **_payload())
    second = store.ingest(actor="source_data", **_payload())
    assert second["snapshot_id"] == first["snapshot_id"]
    assert second["content_hash"] == first["content_hash"]


def test_revised_observations_at_same_as_of_are_refused():
    store = _store()
    store.ingest(actor="source_data", **_payload())
    try:
        store.ingest(
            actor="source_data",
            **_payload(
                observations=[
                    {"period": "2026-01-01", "value": "101.0"},
                    {"period": "2026-04-01", "value": None},
                ]
            ),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "millésime" in error.cause or "révis" in error.cause
    else:
        raise AssertionError("révision au même millésime acceptée")
    # T-01 / F10-P34 : millésime point-in-time ; pas de série révisée pour simuler le passé.


def test_compute_pins_snapshot_hash_and_source():
    store = _store()
    snap = store.ingest(actor="source_data", **_payload())
    envelope = Engine(store.governance, source_data=store).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs={
            "object_id": snap["snapshot_id"],
            "as_of": snap["as_of"],
            "value": "1.25",
            "unit": "1",
        },
    )
    used = envelope["inputs_used"][0]
    assert used["object_id"] == snap["snapshot_id"]
    assert used["hash"] == snap["content_hash"]
    assert used["source"] == "fixture_macro"


def test_compute_refuses_snapshot_with_other_as_of():
    store = _store()
    snap = store.ingest(actor="source_data", **_payload())
    try:
        Engine(store.governance, source_data=store).compute(
            method_id="aqe.placeholder.identity",
            task_id="task-0041",
            inputs={
                "object_id": snap["snapshot_id"],
                "as_of": "2026-10-01T00:00:00Z",
                "value": "1.25",
                "unit": "1",
            },
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("millésime distinct de l'instantané accepté")
