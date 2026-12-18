"""Dépôt Source Data IPCH. Transcription partielle : pas d'analyse définitive."""

from decimal import Decimal
from pathlib import Path

import pytest

from asset_ia.errors import INPUT_INVALID, INSUFFICIENT_DATA, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.governance import Governance
from asset_ia.aqe.engine import Engine
from asset_ia.product.hicp_sd import (
    FOOD_WEIGHT_PERMILLE_2026,
    MISSING_MONTHS,
    TOLERANCE,
    accept_bytes,
    additivity_gaps,
    apply_weight_to_period,
    assert_definitive_allowed,
    contribution_differentials,
    eurostat_additivity,
    file_sha256,
    ingest_downloaded,
    ingest_indices,
    transcription_gaps,
)
from asset_ia.source_data.store import SourceData


RATES = """period,component,annual_rate_pct,contribution_pp
2025-09,all_items,2.2,
2025-09,food_alcohol_tobacco,3.0,0.58
2025-09,energy,-0.4,-0.03
2025-09,non_energy_industrial_goods,0.7,0.19
2025-09,services,3.2,1.49
2026-04,all_items,3.0,
2026-04,food_alcohol_tobacco,2.4,0.46
2026-04,energy,10.8,0.99
2026-04,non_energy_industrial_goods,0.8,0.20
2026-04,services,3.0,1.38
2026-05,all_items,3.2,
2026-05,food_alcohol_tobacco,1.9,0.36
2026-05,energy,10.8,0.98
2026-05,non_energy_industrial_goods,0.9,0.23
2026-05,services,3.5,1.61
2026-06,all_items,2.8,
2026-06,food_alcohol_tobacco,1.5,0.29
2026-06,energy,8.5,0.77
2026-06,non_energy_industrial_goods,0.7,0.18
2026-06,services,3.2,1.51
2026-07,all_items,2.9,
2026-07,food_alcohol_tobacco,1.2,0.23
2026-07,energy,10.3,0.94
2026-07,non_energy_industrial_goods,0.9,0.23
2026-07,services,3.3,1.55
2026-08,all_items,3.2,
2026-08,food_alcohol_tobacco,1.1,0.22
2026-08,energy,14.3,1.29
2026-08,non_energy_industrial_goods,1.2,0.30
2026-08,services,3.0,1.43
2026-09,all_items,3.8,
2026-09,food_alcohol_tobacco,1.3,0.25
2026-09,energy,18.9,1.71
2026-09,non_energy_industrial_goods,1.1,0.29
2026-09,services,3.2,1.52
"""

WEIGHTS = """component,weight_permille_2026
all_items,1000.0
food_alcohol_tobacco,189.4
energy,90.3
non_energy_industrial_goods,252.2
services,468.2
"""


def test_file_without_source_date_or_hash_is_refused():
    body = b"period,component\n"
    digest = file_sha256(body)
    with pytest.raises(AssetError) as missing:
        accept_bytes(body, source="", retrieved_on="2026-11-23", content_hash=digest)
    assert missing.value.code == INPUT_INVALID
    with pytest.raises(AssetError) as no_date:
        accept_bytes(body, source="eurostat", retrieved_on="", content_hash=digest)
    assert no_date.value.code == INPUT_INVALID
    with pytest.raises(AssetError) as no_hash:
        accept_bytes(body, source="eurostat", retrieved_on="2026-11-23", content_hash="")
    assert no_hash.value.code == INPUT_INVALID
    with pytest.raises(AssetError) as wrong:
        accept_bytes(body, source="eurostat", retrieved_on="2026-11-23", content_hash="0" * 64)
    assert wrong.value.code == PRECONDITION_FAILED


def test_partial_transcription_additivity_stays_within_tolerance(tmp_path: Path):
    path = tmp_path / "hicp_ea_2025-09_2026-09_PARTIEL.csv"
    path.write_text(RATES, encoding="utf-8")
    body = path.read_bytes()
    digest = file_sha256(body)
    record = accept_bytes(
        body,
        source="eurostat",
        retrieved_on="2026-11-23",
        content_hash=digest,
        provenance="transcription",
        coverage="partielle",
    )
    assert record["content_hash"] == digest
    assert record["provenance"] == "transcription"
    assert record["coverage"] == "partielle"
    gaps = additivity_gaps(path)
    assert gaps == []
    assert TOLERANCE == Decimal("0.07")
    assert len(MISSING_MONTHS) == 14


def test_weights_2026_are_not_applied_to_2025_09(tmp_path: Path):
    path = tmp_path / "hicp_ea_weights_2026.csv"
    path.write_text(WEIGHTS, encoding="utf-8")
    from asset_ia.product.hicp_sd import food_weight

    assert food_weight(path) == FOOD_WEIGHT_PERMILLE_2026
    assert FOOD_WEIGHT_PERMILLE_2026 == Decimal("189.4")
    with pytest.raises(AssetError) as caught:
        apply_weight_to_period("2025-09", weight_year=2026)
    assert caught.value.code == OUT_OF_DOMAIN


def test_definitive_analysis_waits_for_downloaded_missing_months():
    with pytest.raises(AssetError) as caught:
        assert_definitive_allowed(
            provenance="transcription",
            coverage="partielle",
            present_months=("2025-09", "2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09"),
        )
    assert caught.value.code == INSUFFICIENT_DATA
    assert "14" in caught.value.cause


def test_transcription_gap_is_flagged_and_the_file_stays(tmp_path: Path):
    rates = tmp_path / "rates.csv"
    contributions = tmp_path / "ctr.csv"
    partial = tmp_path / "partial.csv"
    rates.write_text(
        "STRUCTURE,STRUCTURE_ID,STRUCTURE_NAME,freq,Time frequency,unit,Unit of measure,"
        "coicop18,Classification of individual consumption by purpose (COICOP) - 2018,"
        "geo,Geopolitical entity (reporting),TIME_PERIOD,Time,OBS_VALUE,Observation value\n"
        'dataflow,ESTAT:PRC_HICP_MINR(1.0),"HICP - ECOICOP ver.2",M,Monthly,RCH_A,'
        "Annual rate of change,NRG,Energy,EA,Euro area,2026-09,,19.0,\n",
        encoding="utf-8",
    )
    contributions.write_text(
        "STRUCTURE,STRUCTURE_ID,STRUCTURE_NAME,freq,Time frequency,unit,Unit of measure,"
        "coicop18,Classification of individual consumption by purpose (COICOP) - 2018,"
        "geo,Geopolitical entity (reporting),TIME_PERIOD,Time,OBS_VALUE,Observation value\n"
        'dataflow,ESTAT:PRC_HICP_CTR(1.0),"HICP - ECOICOP ver.2",M,Monthly,PC_PNT,'
        "Percentage point,NRG,Energy,EA,Euro area,2026-09,,1.72,\n",
        encoding="utf-8",
    )
    partial.write_text(
        "period,component,annual_rate_pct,contribution_pp\n"
        "2026-09,energy,18.9,1.71\n",
        encoding="utf-8",
    )
    before = partial.read_bytes()
    gaps = transcription_gaps(partial, rates, contributions)
    assert partial.read_bytes() == before
    assert gaps == [
        {
            "period": "2026-09",
            "component": "energy",
            "field": "annual_rate_pct",
            "transcribed": "18.9",
            "downloaded": "19.0",
        },
        {
            "period": "2026-09",
            "component": "energy",
            "field": "contribution_pp",
            "transcribed": "1.71",
            "downloaded": "1.72",
        },
    ]


def _month_files(directory: Path, *, energy_contribution: str) -> tuple:
    rates = directory / "rates.csv"
    contributions = directory / "ctr.csv"
    weights = directory / "iw.csv"
    partial = directory / "partial.csv"
    header = (
        "STRUCTURE,STRUCTURE_ID,STRUCTURE_NAME,freq,Time frequency,unit,Unit of measure,"
        "coicop18,Classification of individual consumption by purpose (COICOP) - 2018,"
        "geo,Geopolitical entity (reporting),TIME_PERIOD,Time,OBS_VALUE,Observation value\n"
    )
    rate_rows = [
        ("TOTAL", "2.2"),
        ("FOOD", "3.0"),
        ("NRG", "-0.4"),
        ("IGD_NNRG", "0.7"),
        ("SERV", "3.2"),
    ]
    rates.write_text(
        header
        + "".join(
            'dataflow,ESTAT:PRC_HICP_MINR(1.0),"HICP - ECOICOP ver.2",M,Monthly,RCH_A,'
            f"Annual rate of change,{code},label,EA,Euro area,2025-09,,{value},\n"
            for code, value in rate_rows
        ),
        encoding="utf-8",
    )
    contribution_rows = [
        ("FOOD", "0.58"),
        ("NRG", energy_contribution),
        ("IGD_NNRG", "0.19"),
        ("SERV", "1.49"),
    ]
    contributions.write_text(
        header
        + "".join(
            'dataflow,ESTAT:PRC_HICP_CTR(1.0),"HICP - ECOICOP ver.2",M,Monthly,PC_PNT,'
            f"Percentage point,{code},label,EA,Euro area,2025-09,,{value},\n"
            for code, value in contribution_rows
        ),
        encoding="utf-8",
    )
    weight_header = (
        "STRUCTURE,STRUCTURE_ID,STRUCTURE_NAME,freq,Time frequency,coicop18,"
        "Classification of individual consumption by purpose (COICOP) - 2018,statinfo,"
        "Statistical information,geo,Geopolitical entity (reporting),TIME_PERIOD,Time,"
        "OBS_VALUE,Observation value\n"
    )
    weight_rows = [
        ("TOTAL", "1000.00"),
        ("FOOD", "189.35"),
        ("NRG", "90.26"),
        ("IGD_NNRG", "252.16"),
        ("SERV", "468.23"),
    ]
    weights.write_text(
        weight_header
        + "".join(
            'dataflow,ESTAT:PRC_HICP_IW(1.0),"HICP - ECOICOP ver.2 - item weights",A,Annual,'
            f"{code},label,IW,Item weights,EA,Euro area,2026,,{value},\n"
            for code, value in weight_rows
        ),
        encoding="utf-8",
    )
    partial.write_text(
        "period,component,annual_rate_pct,contribution_pp\n"
        "2025-09,all_items,2.2,\n"
        "2025-09,food_alcohol_tobacco,3.0,0.58\n"
        "2025-09,energy,-0.4,-0.03\n"
        "2025-09,non_energy_industrial_goods,0.7,0.19\n"
        "2025-09,services,3.2,1.49\n",
        encoding="utf-8",
    )
    return rates, contributions, weights, partial


def test_additivity_failure_blocks_ingest(tmp_path: Path):
    rates, contributions, weights, partial = _month_files(tmp_path, energy_contribution="9.99")
    assert eurostat_additivity(rates, contributions) == ["2025-09"]
    gov = Governance()
    register_institutional_sources(gov)
    with pytest.raises(AssetError) as caught:
        ingest_downloaded(
            SourceData(gov),
            rates=rates,
            contributions=contributions,
            weights=weights,
            transcription=partial,
            as_of="2026-11-25T08:00:53Z",
        )
    assert caught.value.code == INSUFFICIENT_DATA


def test_downloaded_month_is_ingested_with_the_energy_gap_kept(tmp_path: Path):
    rates, contributions, weights, partial = _month_files(tmp_path, energy_contribution="-0.03")
    gov = Governance()
    register_institutional_sources(gov)
    store = SourceData(gov)
    result = ingest_downloaded(
        store,
        rates=rates,
        contributions=contributions,
        weights=weights,
        transcription=partial,
        as_of="2026-11-25T08:00:53Z",
    )
    assert result["additivity_gaps"] == []
    assert result["transcription_gaps"] == []
    assert result["classification"]["same_codes_across_years"] is True
    assert result["classification"]["dimension_coicop_2018"] is True
    assert result["classification"]["rewritten"] is False
    assert result["composition"] == {"geo_codes": ["EA"], "rewritten": False}
    energy = store.get_snapshot(
        next(
            snapshot_id
            for snapshot_id in result["snapshots"]
            if store.get_snapshot(snapshot_id)["series_ref"].endswith("/RCH_A/NRG/EA")
        )
    )
    assert energy["observations"] == [{"period": "2025-09-01", "value": "-0.4"}]
    assert any("COICOP 2018" in item for item in energy["quality"]["breaks"])
    weight = store.get_snapshot(
        next(
            snapshot_id
            for snapshot_id in result["snapshots"]
            if store.get_snapshot(snapshot_id)["series_ref"].endswith("/IW/FOOD/EA")
        )
    )
    assert weight["observations"] == [{"period": "2026-01-01", "value": "189.35"}]
    assert any("2025-09" in item for item in weight["quality"]["breaks"])
    with pytest.raises(AssetError) as caught:
        apply_weight_to_period("2025-09", weight_year=2026)
    assert caught.value.code == OUT_OF_DOMAIN


def _aqe(**inputs):
    payload = {"object_id": "doc-2026-000123", "as_of": "2026-11-25T08:00:53Z", **inputs}
    return Engine().compute(
        method_id="f14.hicp.annual_contribution",
        task_id="task-0041",
        inputs=payload,
    )


def test_ribe_reproduces_published_energy_contribution_within_rounding():
    envelope = _aqe(
        period="2025-09",
        weight_year="2025",
        index_item="144.35",
        index_item_dec_prev="147.08",
        index_item_same_prev="144.89",
        index_item_dec_prev2="146.88",
        index_total_dec_prev="127.07",
        index_total_same_prev="126.60",
        index_total_dec_prev2="124.05",
        weight_this_permille="93.98",
        weight_prev_permille="99.12",
    )
    assert envelope["result"]["formula"] == "ribe_8_42"
    assert envelope["result"]["unit"] == "PC_PNT"
    gap = abs(Decimal(envelope["result"]["value"]) - Decimal("-0.03"))
    assert gap <= Decimal("0.005")


def test_weight_of_another_year_is_refused_by_the_contribution():
    envelope = _aqe(
        period="2025-09",
        weight_year="2026",
        index_item="144.35",
        index_item_dec_prev="147.08",
        index_item_same_prev="144.89",
        index_item_dec_prev2="146.88",
        index_total_dec_prev="127.07",
        index_total_same_prev="126.60",
        index_total_dec_prev2="124.05",
        weight_this_permille="90.26",
        weight_prev_permille="93.98",
    )
    assert envelope["error"]["code"] == OUT_OF_DOMAIN
    assert "2025-09" in envelope["error"]["cause"]


def _series_csv(path: Path, rows: list) -> None:
    header = (
        "STRUCTURE,STRUCTURE_ID,STRUCTURE_NAME,freq,Time frequency,unit,Unit of measure,"
        "coicop18,Classification of individual consumption by purpose (COICOP) - 2018,"
        "geo,Geopolitical entity (reporting),TIME_PERIOD,Time,OBS_VALUE,Observation value\n"
    )
    path.write_text(header + "".join(rows), encoding="utf-8")


def test_differential_flags_only_a_gap_inside_one_published_hundredth(tmp_path: Path):
    index = tmp_path / "index.csv"
    weights = tmp_path / "weights.csv"
    published = tmp_path / "published.csv"
    _series_csv(
        index,
        [
            "dataflow,ESTAT:PRC_HICP_MINR(1.0),HICP,M,Monthly,I15,Index,FOOD,label,EA,Euro area,2023-12,,100,\n",
            "dataflow,ESTAT:PRC_HICP_MINR(1.0),HICP,M,Monthly,I15,Index,TOTAL,label,EA,Euro area,2023-12,,100,\n",
            "dataflow,ESTAT:PRC_HICP_MINR(1.0),HICP,M,Monthly,I15,Index,FOOD,label,EA,Euro area,2024-12,,100,\n",
            "dataflow,ESTAT:PRC_HICP_MINR(1.0),HICP,M,Monthly,I15,Index,TOTAL,label,EA,Euro area,2024-12,,100,\n",
            "dataflow,ESTAT:PRC_HICP_MINR(1.0),HICP,M,Monthly,I15,Index,FOOD,label,EA,Euro area,2025-12,,110,\n",
            "dataflow,ESTAT:PRC_HICP_MINR(1.0),HICP,M,Monthly,I15,Index,TOTAL,label,EA,Euro area,2025-12,,110,\n",
        ],
    )
    _series_csv(
        weights,
        [
            "dataflow,ESTAT:PRC_HICP_IW(1.0),HICP,A,Annual,IW,Item weights,FOOD,label,EA,Euro area,2024,,250.00,\n",
            "dataflow,ESTAT:PRC_HICP_IW(1.0),HICP,A,Annual,IW,Item weights,FOOD,label,EA,Euro area,2025,,250.00,\n",
        ],
    )
    _series_csv(
        published,
        [
            "dataflow,ESTAT:PRC_HICP_CTR(1.0),HICP,M,Monthly,PC_PNT,Percentage point,FOOD,label,EA,Euro area,2025-12,,2.50,\n",
        ],
    )
    result = contribution_differentials(index, weights, published)
    assert result["formula"] == "ribe_8_42"
    assert result["flagged"] == []
    assert result["rewritten"] is False
    assert Decimal(result["max_abs_gap"]) == Decimal("0")
    published.write_text(
        published.read_text(encoding="utf-8").replace("2.50", "2.49"),
        encoding="utf-8",
    )
    flagged = contribution_differentials(index, weights, published)
    assert flagged["flagged"][0]["period"] == "2025-12"
    assert flagged["flagged"][0]["published"] == "2.49"
    published.write_text(
        published.read_text(encoding="utf-8").replace("2.49", "9.99"),
        encoding="utf-8",
    )
    with pytest.raises(AssetError) as caught:
        contribution_differentials(index, weights, published)
    assert caught.value.code == OUT_OF_DOMAIN


def test_deposited_indices_enter_as_i15(tmp_path: Path):
    path = tmp_path / "i15.csv"
    path.write_text(
        "unit,coicop18,TIME_PERIOD,OBS_VALUE\n"
        "I15,TOTAL,2023-12,124.05\n"
        "I15,FOOD,2023-12,135.73\n"
        "I15,NRG,2023-12,146.88\n"
        "I15,IGD_NNRG,2023-12,114.68\n"
        "I15,SERV,2023-12,118.51\n",
        encoding="utf-8",
    )
    gov = Governance()
    register_institutional_sources(gov)
    created = ingest_indices(SourceData(gov), path, as_of="2026-11-25T08:00:53Z")
    assert len(created) == 5
    assert {item["unit"] for item in created} == {"I15"}
    assert {item["series_ref"] for item in created} == {
        "prc_hicp_minr/M/I15/TOTAL/EA",
        "prc_hicp_minr/M/I15/FOOD/EA",
        "prc_hicp_minr/M/I15/NRG/EA",
        "prc_hicp_minr/M/I15/IGD_NNRG/EA",
        "prc_hicp_minr/M/I15/SERV/EA",
    }
