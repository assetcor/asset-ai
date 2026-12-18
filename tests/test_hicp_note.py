"""Brouillon IPCH : les chiffres sortent des fichiers, octobre 2026 n'entre pas."""

from decimal import Decimal
from pathlib import Path

import pytest

from asset_ia.aqe.f14.contribution import ribe_annual
from asset_ia.errors import OUT_OF_DOMAIN, AssetError
from asset_ia.product.hicp_note import build_note, render_note

HEADER = (
    "STRUCTURE,STRUCTURE_ID,STRUCTURE_NAME,freq,Time frequency,unit,Unit of measure,"
    "coicop18,Classification of individual consumption by purpose (COICOP) - 2018,"
    "geo,Geopolitical entity (reporting),TIME_PERIOD,Time,OBS_VALUE,Observation value\n"
)
CODES = ("TOTAL", "FOOD", "NRG", "IGD_NNRG", "SERV")
COMPONENTS = ("FOOD", "NRG", "IGD_NNRG", "SERV")


def _row(unit: str, code: str, period: str, value: str) -> str:
    return (
        'dataflow,ESTAT:TEST(1.0),"HICP - ECOICOP ver.2",M,Monthly,'
        f"{unit},label,{code},label,EA,Euro area,{period},,{value},\n"
    )


def _periods() -> list:
    found = ["2023-12"]
    for year in (2024, 2025):
        for month in range(1, 13):
            found.append(f"{year:04d}-{month:02d}")
    for month in range(1, 10):
        found.append(f"2026-{month:02d}")
    return found


def _level(period: str) -> str:
    return "110" if period == "2025-12" else "100"


def _contribution(code: str, period: str) -> str:
    year, month = period.split("-")
    value = ribe_annual(
        {
            "period": period,
            "weight_year": year,
            "index_item": _level(period),
            "index_item_dec_prev": _level(f"{int(year) - 1:04d}-12"),
            "index_item_same_prev": _level(f"{int(year) - 1:04d}-{month}"),
            "index_item_dec_prev2": _level(f"{int(year) - 2:04d}-12"),
            "index_total_dec_prev": _level(f"{int(year) - 1:04d}-12"),
            "index_total_same_prev": _level(f"{int(year) - 1:04d}-{month}"),
            "index_total_dec_prev2": _level(f"{int(year) - 2:04d}-12"),
            "weight_this_permille": "999.00" if year == "2026" else "250.00",
            "weight_prev_permille": "250.00",
        }
    )
    return format(value["value"], "f")


def _write_fixture(directory: Path) -> dict:
    rates = directory / "rates.csv"
    contributions = directory / "ctr.csv"
    weights = directory / "iw.csv"
    index = directory / "i15.csv"
    transcription = directory / "partial.csv"
    window = [period for period in _periods() if period >= "2025-01"]
    points = {period: {code: _contribution(code, period) for code in COMPONENTS} for period in window}
    rate_rows = []
    contribution_rows = []
    for period in window:
        total = format(sum((Decimal(points[period][code]) for code in COMPONENTS), Decimal("0")), "f")
        rate_rows.append(_row("RCH_A", "TOTAL", period, total))
        for code in COMPONENTS:
            rate_rows.append(_row("RCH_A", code, period, "10.0" if period == "2025-12" else "1.0"))
            contribution_rows.append(_row("PC_PNT", code, period, points[period][code]))
    index_rows = [_row("I15", code, period, _level(period)) for period in _periods() for code in CODES]
    weight_rows = [
        _row("IW", code, year, value)
        for year, value in (("2024", "250.00"), ("2025", "250.00"), ("2026", "999.00"))
        for code in CODES
    ]
    rates.write_text(HEADER + "".join(rate_rows), encoding="utf-8")
    contributions.write_text(HEADER + "".join(contribution_rows), encoding="utf-8")
    weights.write_text(HEADER + "".join(weight_rows), encoding="utf-8")
    index.write_text(HEADER + "".join(index_rows), encoding="utf-8")
    total_2025_12 = format(sum((Decimal(points["2025-12"][code]) for code in COMPONENTS), Decimal("0")), "f")
    transcription.write_text(
        "period,component,annual_rate_pct,contribution_pp\n"
        f"2025-12,all_items,{total_2025_12},\n"
        "2025-12,food_alcohol_tobacco,10.0," + points["2025-12"]["FOOD"] + "\n"
        "2025-12,energy,9.9," + points["2025-12"]["NRG"] + "\n"
        "2025-12,non_energy_industrial_goods,10.0," + points["2025-12"]["IGD_NNRG"] + "\n"
        "2025-12,services,10.0," + points["2025-12"]["SERV"] + "\n",
        encoding="utf-8",
    )
    return {
        "rates": rates,
        "contributions": contributions,
        "weights": weights,
        "index": index,
        "transcription": transcription,
    }


def test_draft_uses_downloaded_values_and_keeps_the_transcription_gap(tmp_path: Path):
    paths = _write_fixture(tmp_path)
    note = build_note(retrieved_on="2026-11-25", **paths)
    assert note["publication"] == "interne_brouillon"
    assert note["publishable"] is False
    assert note["causality"] == "aucune"
    assert note["recommendation"] is None
    assert note["review"]["fiches_validated"] == []
    assert note["october_2026"]["status"] == "absent"
    assert "provisoire" in note["october_2026"]["reason"]
    assert note["geo"]["composition"].startswith("EA20")
    assert "ECOICOP v2" in note["classification"]["label"]
    assert note["additivity"]["passed"] is True
    assert Decimal(note["additivity"]["reported_max"]) == Decimal("0.05")
    assert len(note["months"]) == 21
    month = next(item for item in note["months"] if item["period"] == "2025-12")
    assert month["annual_rate_pct"]["energie"] == "10.0"
    assert Decimal(month["contribution_pp"]["energie"]) == Decimal("2.5")
    assert Decimal(month["biens_hors_energie_pp"]) == Decimal("5")
    assert Decimal(month["contribution_composantes_non_energetiques_pp"]) == Decimal("7.5")
    assert note["weights"]["2025"]["energie"] == "250.00"
    assert note["weights"]["2026"]["energie"] == "999.00"
    assert note["transcription_gaps"] == [
        {
            "period": "2025-12",
            "component": "energy",
            "field": "annual_rate_pct",
            "transcribed": "9.9",
            "downloaded": "10.0",
        }
    ]
    text = render_note(note)
    assert "non publiable" in text
    assert "Aucune causalité n'est affirmée." in text
    assert "contribution des composantes non énergétiques" in text
    assert "IPCH hors énergie pts" not in text
    assert "alimentation, alcool, tabac" in text
    assert "EA20" in text and "EA21" in text
    assert "ECOICOP v2" in text
    december = next(line for line in text.splitlines() if line.startswith("| 2025-12 "))
    assert month["contribution_pp"]["energie"] in december
    assert "999.00" not in december
    assert "Révision de millésime" in text
    assert "9.9" in text
    assert Decimal(month["biens_hors_energie_pp"]) == Decimal("5.0")


def test_october_2026_is_refused(tmp_path: Path):
    paths = _write_fixture(tmp_path)
    with paths["rates"].open("a", encoding="utf-8") as handle:
        handle.write(_row("RCH_A", "TOTAL", "2026-10", "1.0"))
    with pytest.raises(AssetError) as caught:
        build_note(retrieved_on="2026-11-25", **paths)
    assert caught.value.code == OUT_OF_DOMAIN
