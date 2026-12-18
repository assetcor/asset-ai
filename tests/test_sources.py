from datetime import date
from pathlib import Path

import pytest

from akb.adapters import SourceAdapter
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.governance.watch import Watch

START = __import__("datetime").datetime(2026, 11, 16, 12, 0, tzinfo=__import__("datetime").timezone.utc)


def _gov():
    return Governance(Clock(START))


def _source(gov, **overrides):
    fields = dict(
        actor="orchestrator",
        source_id="interne_test",
        name="Jeu interne",
        provider_kind="interne",
        tier=5,
        access_method="manuel",
        auth_required=False,
        key_ref=None,
        rate_limit_note="limites lues le 2026-11-16 dans le registre ; pas de quota",
        license_class="interne",
        terms_checked_on=date(2026, 11, 16),
    )
    fields.update(overrides)
    return gov.register_source(**fields)


def test_source_is_recorded_without_a_secret():
    gov = _gov()
    record = _source(gov, auth_required=True, key_ref="FRED_API_KEY")
    assert record["key_ref"] == "FRED_API_KEY"
    assert "secret" not in str(record).lower()


def test_key_value_is_not_a_key_ref():
    gov = _gov()
    with pytest.raises(AssetError) as caught:
        _source(gov, auth_required=True, key_ref="sk-not-a-name")
    assert caught.value.code == INPUT_INVALID


def test_tgv13_stale_terms_raise_an_alert():
    gov = _gov()
    _source(gov, terms_checked_on=date(2026, 10, 1))
    watch = Watch(gov)
    alerts = watch.raise_stale_terms_alerts()
    assert alerts[0]["source_id"] == "interne_test"
    assert alerts[0]["age_days"] > 30
    assert any(event["action"] == "alert.stale_terms" for event in gov.journal.events)


def test_fresh_terms_do_not_alert():
    gov = _gov()
    _source(gov)
    assert Watch(gov).raise_stale_terms_alerts() == []


def test_adapter_reads_limits_from_the_registry():
    gov = _gov()
    source = _source(gov)
    adapter = SourceAdapter(source)
    assert adapter.rate_policy() == source["rate_limit_note"]
    assert adapter.health()["health_status"] == "ok"


def test_adapter_refuses_without_rate_note():
    adapter = SourceAdapter({"source_id": "x", "access_method": "api", "rate_limit_note": ""})
    with pytest.raises(AssetError) as caught:
        adapter.health()
    assert caught.value.code == PRECONDITION_FAILED


def test_adapter_module_has_no_hardcoded_quota():
    text = Path("akb/adapters/base.py").read_text(encoding="utf-8")
    for needle in ("requests per", "req/s", "1000", "rate_limit ="):
        assert needle not in text
