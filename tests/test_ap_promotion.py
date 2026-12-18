from copy import deepcopy

from asset_ia.akb.asset_play.promotion import (
    eligible_candidates,
    promotion_eligibility,
    propose_candidate,
)
from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.errors import PRECONDITION_FAILED, AssetError


def _published(report: dict, *, report_id: str, snapshot_id: str, taken_at: str) -> dict:
    out = deepcopy(report)
    out["report_id"] = report_id
    out["kind"] = "publie"
    out["status"] = "publie"
    out["snapshot"] = dict(out["snapshot"])
    out["snapshot"]["snapshot_id"] = snapshot_id
    out["snapshot"]["taken_at"] = taken_at
    out["created_at"] = taken_at
    out["sent_at"] = taken_at.replace("08:17", "19:00") if "08:17" in taken_at else "2026-10-12T19:00:00Z"
    out.pop("reference_report_id", None)
    return out


def test_t7_established_on_ten_subjects_is_refused():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    try:
        propose_candidate(archive, "apr-aai-20261021-v3", "trades_par_sujet")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "T7" in error.cause
        assert "10" in error.cause
        assert "30" in error.cause
    else:
        raise AssertionError("T7 : promotion sur 10 sujets acceptée")
    # AP-04 : établi sur 10 sujets n'est pas promu ; seuil 30 + humain.


def test_eligibility_lists_missing_conditions_for_aai_v3():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    gate = promotion_eligibility(archive, "apr-aai-20261021-v3", "trades_par_sujet")
    codes = {item["code"] for item in gate["missing"]}
    assert gate["eligible"] is False
    assert "essai" in codes
    assert "effectif" in codes
    assert gate["n"] == 10
    assert gate["required_n"] == 30
    assert gate["level"] == "etabli"
    assert gate["simulated"] is True
    assert gate["allowed_reading"]
    assert gate["forbidden_reading"]


def test_eligible_candidates_empty_today():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    assert eligible_candidates(archive) == []


def test_published_with_ten_subjects_still_blocked():
    archive = AssetPlayArchive()
    report = _published(
        load_aai_v3(),
        report_id="apr-aai-20261012-v3",
        snapshot_id="apc-20261012-1017",
        taken_at="2026-10-12T08:17:00Z",
    )
    archive.deposit(report)
    gate = promotion_eligibility(archive, report["report_id"], "trades_par_sujet")
    codes = {item["code"] for item in gate["missing"]}
    assert "effectif" in codes
    assert "essai" not in codes
    try:
        propose_candidate(archive, report["report_id"], "trades_par_sujet")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("publié à 10 sujets promu")


def test_non_etabli_is_never_promoted():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    gate = promotion_eligibility(archive, "apr-aai-20261021-v3", "signal_bitcoin")
    codes = {item["code"] for item in gate["missing"]}
    assert "non_etabli" in codes
    assert gate["eligible"] is False


def test_agent_cannot_validate_knowledge():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    try:
        propose_candidate(
            archive,
            "apr-aai-20261021-v3",
            "trades_par_sujet",
            knowledge_status="Validated",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "humain" in error.cause or "T7" in error.cause
    else:
        raise AssertionError("agent a validé une connaissance")
