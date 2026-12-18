"""Parcours D — rapport hebdomadaire Asset Play. Guide partie 4. Pas d'e-mail, pas de joueurs."""

from datetime import datetime, timedelta, timezone

from asset_ia.akb.asset_play.compare import reports_for_comparison
from asset_ia.akb.asset_play.mapper import PLAYER_KEYS
from asset_ia.akb.asset_play.parcours_d import refuse_live_email, run_weekly_archive
from asset_ia.akb.asset_play.promotion import promotion_eligibility
from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.governance.watch import Watch
from asset_ia.loop import AssetIA


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def test_missing_weekly_beat_raises_alert():
    gov = Governance(Clock(START))
    watch = Watch(gov)
    gov.clock.advance(timedelta(days=8))
    alerts = watch.raise_missing_alerts()
    assert any(item["task"] == "weekly_play_report" for item in alerts)


def test_live_email_is_refused():
    gov = Governance(Clock(START))
    try:
        refuse_live_email(gov)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("e-mail envoyé depuis Asset IA")
    assert any(event["action"] == "delivery.skipped" for event in gov.journal.events)


def test_twelve_steps_archive_fixture_without_player_data():
    system = AssetIA(Clock(START))
    archive = AssetPlayArchive()
    outcome = run_weekly_archive(system, archive)
    report = load_aai_v3()
    stored = archive.by_id[report["report_id"]]
    assert outcome["heartbeat"]["details"]["task"] == "weekly_play_report"
    assert len(stored["parts"]) == 12
    assert len(stored["results"]) == 18
    assert stored["hash"]
    html = archive.renders[f"{stored['report_id']}:html"]["content"]
    assert str(stored["snapshot"]["trades"]) in html
    assert stored["snapshot"]["snapshot_id"] in system.governance.objects
    assert stored["report_id"] in system.governance.objects
    payload = str(stored)
    assert not any(key in payload for key in PLAYER_KEYS)
    assert outcome["delivery"] == "skipped"
    assert reports_for_comparison(archive) == []
    eligibility = promotion_eligibility(archive, stored["report_id"], "volume")
    assert eligibility["eligible"] is False
    assert any(item["code"] == "essai" for item in eligibility["missing"])
    assert "weekly_play_report" not in system.watch.missing()
