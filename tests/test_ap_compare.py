from copy import deepcopy

from asset_ia.akb.asset_play.compare import compare_reports, reports_for_comparison
from asset_ia.akb.asset_play.entry import admit_report
from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.errors import AMBIGUOUS_INPUT, PRECONDITION_FAILED, AssetError


def _published(
    report: dict,
    *,
    report_id: str,
    snapshot_id: str,
    taken_at: str,
    created_at: str,
    sent_at: str,
    reference: str = None,
) -> dict:
    out = deepcopy(report)
    out["report_id"] = report_id
    out["kind"] = "publie"
    out["status"] = "publie"
    out["snapshot"] = dict(out["snapshot"])
    out["snapshot"]["snapshot_id"] = snapshot_id
    out["snapshot"]["taken_at"] = taken_at
    out["created_at"] = created_at
    out["sent_at"] = sent_at
    if reference is None:
        out.pop("reference_report_id", None)
    else:
        out["reference_report_id"] = reference
    return out


def _first() -> dict:
    return _published(
        load_aai_v3(),
        report_id="apr-aai-20261012-v3",
        snapshot_id="apc-20261012-1017",
        taken_at="2026-10-12T08:17:00Z",
        created_at="2026-10-12T19:00:00Z",
        sent_at="2026-10-12T19:00:00Z",
    )


def _second(*, reference: str = "apr-aai-20261012-v3") -> dict:
    return _published(
        load_aai_v3(),
        report_id="apr-aai-20261019-v3",
        snapshot_id="apc-20261019-1017",
        taken_at="2026-10-19T08:17:00Z",
        created_at="2026-10-19T19:00:00Z",
        sent_at="2026-10-19T19:00:00Z",
        reference=reference,
    )


def test_t4_first_published_without_reference_warns():
    archive = AssetPlayArchive()
    warnings = admit_report(_first(), archive=archive)
    assert any("T4" in item for item in warnings)
    archive.deposit(_first())
    assert archive.by_id["apr-aai-20261012-v3"]["kind"] == "publie"


def test_t4_next_published_without_reference_is_refused():
    archive = AssetPlayArchive()
    archive.deposit(_first())
    later = _second(reference=None)
    try:
        admit_report(later, archive=archive)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-07" in error.cause
    else:
        raise AssertionError("T4 : publié suivant sans référence accepté")


def test_ck07_reference_must_exist_be_published_and_prior_day():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    later = _second(reference="apr-aai-20261021-v3")
    try:
        admit_report(later, archive=archive)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-07" in error.cause
    else:
        raise AssertionError("référence essai acceptée")


def test_published_with_prior_published_reference_is_admitted():
    archive = AssetPlayArchive()
    archive.deposit(_first())
    later = _second()
    assert admit_report(later, archive=archive) == []
    archive.deposit(later)


def test_same_day_reference_is_refused():
    archive = AssetPlayArchive()
    first = _first()
    archive.deposit(first)
    twin = _published(
        load_aai_v3(),
        report_id="apr-aai-20261012-v4",
        snapshot_id="apc-20261012-1018",
        taken_at="2026-10-12T09:17:00Z",
        created_at="2026-10-12T19:30:00Z",
        sent_at="2026-10-12T19:30:00Z",
        reference=first["report_id"],
    )
    try:
        admit_report(twin, archive=archive)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "CK-07" in error.cause
    else:
        raise AssertionError("référence du même jour acceptée")
    # AP-03 : pas d'auto-comparaison au même jour ; référence = jour précédent.


def test_essai_with_dangling_reference_still_admits():
    warnings = admit_report(load_aai_v3(), archive=AssetPlayArchive())
    assert warnings == []


def test_t5_essai_is_excluded_from_comparison_list():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    archive.deposit(_first())
    ids = [item["report_id"] for item in reports_for_comparison(archive)]
    assert "apr-aai-20261021-v3" not in ids
    assert ids == ["apr-aai-20261012-v3"]


def test_t5_comparing_an_essai_is_refused():
    archive = AssetPlayArchive()
    archive.deposit(load_aai_v3())
    archive.deposit(_first())
    try:
        compare_reports(archive, "apr-aai-20261021-v3", "apr-aai-20261012-v3")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "T5" in error.cause
    else:
        raise AssertionError("T5 : essai comparé")


def test_compare_two_published_reads_json_values():
    archive = AssetPlayArchive()
    first = _first()
    later = _second()
    later["results"][1]["value"] = {"mean": 73, "median": 11, "max": 497}
    archive.deposit(first)
    archive.deposit(later)
    compared = compare_reports(archive, first["report_id"], later["report_id"])
    median = [
        item
        for item in compared["deltas"]
        if item["key"] == "trades_par_sujet" and item["field"] == "median"
    ][0]
    assert median["from_value"] == 9
    assert median["to_value"] == 11
    assert median["delta"] == 2
    assert median["level_from"] == "etabli"
    assert median["level_to"] == "etabli"
    assert compared["from_id"] == first["report_id"]
    assert compared["to_id"] == later["report_id"]
    assert compared["simulated"] is True


def test_ck11_protocol_change_blocks_comparison():
    archive = AssetPlayArchive()
    first = _first()
    later = _second()
    later["protocol"] = dict(later["protocol"])
    later["protocol"]["after_lot_days"] = 14
    later["protocol_id"] = "aai-v3-windows-2"
    archive.deposit(first)
    archive.deposit(later)
    try:
        compare_reports(archive, first["report_id"], later["report_id"])
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
        assert "CK-11" in error.cause
    else:
        raise AssertionError("protocoles différents comparés")
