"""Dépôt manuel IPCH (sd). Transcription ≠ téléchargement. Pas d'analyse définitive partielle."""

from __future__ import annotations

import csv
import hashlib
import io
from decimal import Decimal
from pathlib import Path
from typing import Sequence

from asset_ia.aqe.f14.contribution import ribe_annual
from asset_ia.errors import (
    INPUT_INVALID,
    INSUFFICIENT_DATA,
    OUT_OF_DOMAIN,
    PRECONDITION_FAILED,
    AssetError,
)

TOLERANCE = Decimal("0.07")
ADDITIVITY_REPORTED_MAX = Decimal("0.05")
ROUNDING_HALF = Decimal("0.005")
PUBLISHED_UNIT = Decimal("0.01")
FOOD_WEIGHT_PERMILLE_2026 = Decimal("189.4")
DETAIL = (
    "food_alcohol_tobacco",
    "energy",
    "non_energy_industrial_goods",
    "services",
)
MISSING_MONTHS = (
    "2025-01",
    "2025-02",
    "2025-03",
    "2025-04",
    "2025-05",
    "2025-06",
    "2025-07",
    "2025-08",
    "2025-10",
    "2025-11",
    "2025-12",
    "2026-01",
    "2026-02",
    "2026-03",
)


def file_sha256(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()


def accept_bytes(
    body: bytes,
    *,
    source: str,
    retrieved_on: str,
    content_hash: str,
    provenance: str = "transcription",
    coverage: str = "partielle",
) -> dict:
    if not source or not str(source).strip():
        raise AssetError(INPUT_INVALID, "source obligatoire")
    if not retrieved_on or not str(retrieved_on).strip():
        raise AssetError(INPUT_INVALID, "date de récupération obligatoire")
    if not content_hash or not str(content_hash).strip():
        raise AssetError(INPUT_INVALID, "empreinte obligatoire")
    digest = file_sha256(body)
    if digest != content_hash:
        raise AssetError(PRECONDITION_FAILED, "empreinte différente du fichier")
    return {
        "source": source.strip(),
        "retrieved_on": retrieved_on.strip(),
        "content_hash": digest,
        "provenance": provenance,
        "coverage": coverage,
    }


def additivity_gaps(path: Path) -> list:
    text = path.read_text(encoding="utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    by_period = {}
    for row in rows:
        by_period.setdefault(row["period"], []).append(row)
    gaps = []
    for period, items in by_period.items():
        total = None
        parts = Decimal("0")
        seen = set()
        for item in items:
            component = item["component"]
            if component == "all_items":
                total = Decimal(item["annual_rate_pct"])
                continue
            if component not in DETAIL:
                raise AssetError(INPUT_INVALID, f"composante inconnue : {component}")
            seen.add(component)
            parts += Decimal(item["contribution_pp"])
        if total is None or seen != set(DETAIL):
            raise AssetError(INSUFFICIENT_DATA, f"mois incomplet : {period}")
        if abs(parts - total) > TOLERANCE:
            gaps.append(period)
    return gaps


def food_weight(path: Path) -> Decimal:
    rows = list(csv.DictReader(io.StringIO(path.read_text(encoding="utf-8"))))
    for row in rows:
        if row["component"] == "food_alcohol_tobacco":
            return Decimal(row["weight_permille_2026"])
    raise AssetError(INPUT_INVALID, "poids alimentation absent")


def apply_weight_to_period(period: str, *, weight_year: int) -> None:
    if weight_year == 2026 and period < "2026-01":
        raise AssetError(
            OUT_OF_DOMAIN,
            "poids 2026 refusés sur 2025-09",
        )


def assert_definitive_allowed(
    *,
    provenance: str,
    coverage: str,
    present_months: Sequence[str],
) -> None:
    missing = [month for month in MISSING_MONTHS if month not in present_months]
    if provenance != "telechargement" or coverage != "complete" or missing:
        raise AssetError(
            INSUFFICIENT_DATA,
            f"analyse définitive refusée : {len(missing)} mois manquants, "
            "CSV téléchargé requis",
        )


CODE_TO_COMPONENT = {
    "TOTAL": "all_items",
    "FOOD": "food_alcohol_tobacco",
    "NRG": "energy",
    "IGD_NNRG": "non_energy_industrial_goods",
    "SERV": "services",
}
RATE_UNIT = "RCH_A"
CONTRIBUTION_UNIT = "PC_PNT"
WEIGHT_UNIT = "IW"
INDEX_UNIT = "I15"
CUTOFF_MONTH = "2026-09"
RATE_SERIES = ("TOTAL", "FOOD", "NRG", "IGD_NNRG", "SERV")
CONTRIBUTION_SERIES = ("FOOD", "NRG", "IGD_NNRG", "SERV")


def _month_range(start: str, end: str) -> list[str]:
    year, month = (int(part) for part in start.split("-"))
    last_year, last_month = (int(part) for part in end.split("-"))
    found: list[str] = []
    while (year, month) <= (last_year, last_month):
        found.append(f"{year:04d}-{month:02d}")
        month += 1
        if month == 13:
            month = 1
            year += 1
    return found


def _observation_index(rows: Sequence[dict], unit: str) -> dict[tuple[str, str], str]:
    index: dict[tuple[str, str], str] = {}
    for row in rows:
        if _measure(row) != unit:
            continue
        index[(_month(row["TIME_PERIOD"]), row["coicop18"])] = row["OBS_VALUE"]
    return index


def pilot_dated_vintage_diffs(
    old_rates: Path,
    old_contributions: Path,
    new_rates: Path,
    new_contributions: Path,
    *,
    start: str = "2025-01",
    end: str = CUTOFF_MONTH,
) -> list[dict]:
    """Écarts janv.–sept. entre deux jeux Eurostat (fiche datée). Chiffres CSV uniquement."""
    _, old_rate_rows = read_eurostat_csv(old_rates)
    _, old_ctr_rows = read_eurostat_csv(old_contributions)
    _, new_rate_rows = read_eurostat_csv(new_rates)
    _, new_ctr_rows = read_eurostat_csv(new_contributions)
    old_rates_ix = _observation_index(old_rate_rows, RATE_UNIT)
    new_rates_ix = _observation_index(new_rate_rows, RATE_UNIT)
    old_ctr_ix = _observation_index(old_ctr_rows, CONTRIBUTION_UNIT)
    new_ctr_ix = _observation_index(new_ctr_rows, CONTRIBUTION_UNIT)
    diffs: list[dict] = []
    for period in _month_range(start, end):
        for code in RATE_SERIES:
            key = (period, code)
            old_value = old_rates_ix.get(key)
            new_value = new_rates_ix.get(key)
            if old_value is None or new_value is None:
                raise AssetError(
                    INSUFFICIENT_DATA,
                    f"observation absente : {code} {period}",
                )
            if old_value != new_value:
                diffs.append(
                    {
                        "period": period,
                        "component": CODE_TO_COMPONENT[code],
                        "field": "annual_rate_pct",
                        "ancienne_valeur": old_value,
                        "nouvelle_valeur": new_value,
                    }
                )
        for code in CONTRIBUTION_SERIES:
            key = (period, code)
            old_value = old_ctr_ix.get(key)
            new_value = new_ctr_ix.get(key)
            if old_value is None or new_value is None:
                raise AssetError(
                    INSUFFICIENT_DATA,
                    f"observation absente : {code} {period}",
                )
            if old_value != new_value:
                diffs.append(
                    {
                        "period": period,
                        "component": CODE_TO_COMPONENT[code],
                        "field": "contribution_pp",
                        "ancienne_valeur": old_value,
                        "nouvelle_valeur": new_value,
                    }
                )
    return diffs


def read_eurostat_csv(path: Path) -> tuple:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise AssetError(INPUT_INVALID, "CSV Eurostat sans en-tête")
        rows = list(reader)
    return tuple(reader.fieldnames), rows


def _measure(row: dict) -> str:
    if row.get("unit"):
        return row["unit"]
    if row.get("statinfo"):
        return row["statinfo"]
    raise AssetError(INPUT_INVALID, "unité absente")


def _month(period: str) -> str:
    text = str(period).strip()
    if len(text) == 4:
        return text
    return text[:7]


def _store_period(period: str) -> str:
    text = str(period).strip()
    if len(text) == 4:
        return f"{text}-01-01"
    if len(text) == 7:
        return f"{text}-01"
    return text


def transcription_gaps(transcription: Path, rates: Path, contributions: Path) -> list:
    """Écarts relevés. La transcription n'est pas réécrite."""
    partial = list(csv.DictReader(io.StringIO(transcription.read_text(encoding="utf-8"))))
    _, rate_rows = read_eurostat_csv(rates)
    _, contribution_rows = read_eurostat_csv(contributions)
    rate_index = {
        (_month(row["TIME_PERIOD"]), row["coicop18"]): row["OBS_VALUE"] for row in rate_rows
    }
    contribution_index = {
        (_month(row["TIME_PERIOD"]), row["coicop18"]): row["OBS_VALUE"]
        for row in contribution_rows
    }
    component_code = {name: code for code, name in CODE_TO_COMPONENT.items()}
    gaps = []
    for row in partial:
        code = component_code[row["component"]]
        key = (row["period"], code)
        downloaded_rate = rate_index.get(key)
        if downloaded_rate != row["annual_rate_pct"]:
            gaps.append(
                {
                    "period": row["period"],
                    "component": row["component"],
                    "field": "annual_rate_pct",
                    "transcribed": row["annual_rate_pct"],
                    "downloaded": downloaded_rate,
                }
            )
        if row["component"] == "all_items":
            continue
        downloaded_contribution = contribution_index.get(key)
        if downloaded_contribution != row["contribution_pp"]:
            gaps.append(
                {
                    "period": row["period"],
                    "component": row["component"],
                    "field": "contribution_pp",
                    "transcribed": row["contribution_pp"],
                    "downloaded": downloaded_contribution,
                }
            )
    return gaps


def _period_totals(rates: Path, contributions: Path) -> dict:
    _, rate_rows = read_eurostat_csv(rates)
    _, contribution_rows = read_eurostat_csv(contributions)
    totals = {}
    for row in rate_rows:
        if row["coicop18"] != "TOTAL" or _measure(row) != RATE_UNIT:
            continue
        month = _month(row["TIME_PERIOD"])
        if month > CUTOFF_MONTH:
            raise AssetError(OUT_OF_DOMAIN, "mois au-delà de 2026-09 refusé")
        totals[month] = Decimal(row["OBS_VALUE"])
    parts = {}
    for row in contribution_rows:
        if _measure(row) != CONTRIBUTION_UNIT or row["coicop18"] not in CONTRIBUTION_SERIES:
            continue
        month = _month(row["TIME_PERIOD"])
        if month > CUTOFF_MONTH:
            raise AssetError(OUT_OF_DOMAIN, "mois au-delà de 2026-09 refusé")
        parts.setdefault(month, {})[row["coicop18"]] = Decimal(row["OBS_VALUE"])
    result = {}
    for month, total in sorted(totals.items()):
        found = parts.get(month, {})
        if set(found) != set(CONTRIBUTION_SERIES):
            raise AssetError(INSUFFICIENT_DATA, f"mois incomplet : {month}")
        result[month] = {
            "published_total": total,
            "sum_contributions": sum(found.values(), Decimal("0")),
        }
    return result


def eurostat_additivity(rates: Path, contributions: Path) -> list:
    gaps = []
    for month, row in _period_totals(rates, contributions).items():
        if abs(row["sum_contributions"] - row["published_total"]) > TOLERANCE:
            gaps.append(month)
    return gaps


def additivity_max_gap(rates: Path, contributions: Path) -> Decimal:
    maximum = Decimal("0")
    for row in _period_totals(rates, contributions).values():
        gap = abs(row["sum_contributions"] - row["published_total"])
        if gap > maximum:
            maximum = gap
    return maximum


def classification_note(fieldnames: Sequence[str], rows: Sequence[dict]) -> dict:
    names = sorted({row.get("STRUCTURE_NAME", "") for row in rows if row.get("STRUCTURE_NAME")})
    years = {}
    for row in rows:
        period = _month(row["TIME_PERIOD"])
        year = period[:4]
        years.setdefault(year, set()).add(row["coicop18"])
    same_codes = len(years) <= 1 or len(set(frozenset(codes) for codes in years.values())) == 1
    return {
        "structure_names": names,
        "dimension_coicop_2018": any("2018" in name for name in fieldnames),
        "same_codes_across_years": same_codes,
        "rewritten": False,
    }


def composition_note(rows: Sequence[dict]) -> dict:
    return {
        "geo_codes": sorted({row["geo"] for row in rows}),
        "rewritten": False,
    }


def ingest_downloaded(
    store,
    *,
    rates: Path,
    contributions: Path,
    weights: Path,
    transcription: Path,
    as_of: str,
) -> dict:
    """Ingestion après additivité. N'écrit pas la note de recherche."""
    gaps = eurostat_additivity(rates, contributions)
    if gaps:
        raise AssetError(
            INSUFFICIENT_DATA,
            f"additivité hors tolérance : {', '.join(gaps)}",
        )
    noted = transcription_gaps(transcription, rates, contributions)
    rate_fields, rate_rows = read_eurostat_csv(rates)
    contribution_fields, contribution_rows = read_eurostat_csv(contributions)
    weight_fields, weight_rows = read_eurostat_csv(weights)
    classified = [
        classification_note(rate_fields, rate_rows),
        classification_note(contribution_fields, contribution_rows),
        classification_note(weight_fields, weight_rows),
    ]
    structure_names = []
    for item in classified:
        for name in item["structure_names"]:
            if name not in structure_names:
                structure_names.append(name)
    shared = [
        "intitulés non réconciliés : " + " | ".join(structure_names),
        "dimension COICOP 2018 dans l'en-tête ; aucun code modifié",
        "geo déposé : " + ",".join(composition_note(rate_rows)["geo_codes"]),
    ]
    snapshots = []
    snapshots.extend(
        _ingest_group(
            store,
            rows=rate_rows,
            codes=RATE_SERIES,
            dataset="prc_hicp_minr",
            unit=RATE_UNIT,
            frequency="M",
            as_of=as_of,
            breaks=shared,
            extra_breaks=_energy_breaks(noted, "annual_rate_pct"),
        )
    )
    snapshots.extend(
        _ingest_group(
            store,
            rows=contribution_rows,
            codes=CONTRIBUTION_SERIES,
            dataset="prc_hicp_ctr",
            unit=CONTRIBUTION_UNIT,
            frequency="M",
            as_of=as_of,
            breaks=shared,
            extra_breaks=_energy_breaks(noted, "contribution_pp"),
        )
    )
    snapshots.extend(
        _ingest_group(
            store,
            rows=weight_rows,
            codes=RATE_SERIES,
            dataset="prc_hicp_iw",
            unit=WEIGHT_UNIT,
            frequency="A",
            as_of=as_of,
            breaks=shared + ["poids 2026 non appliqués à 2025-09"],
            extra_breaks={},
        )
    )
    return {
        "additivity_gaps": gaps,
        "transcription_gaps": noted,
        "classification": {
            "structure_names": structure_names,
            "dimension_coicop_2018": all(item["dimension_coicop_2018"] for item in classified),
            "same_codes_across_years": all(item["same_codes_across_years"] for item in classified),
            "rewritten": False,
        },
        "composition": composition_note(rate_rows + contribution_rows + weight_rows),
        "snapshots": snapshots,
    }


def ingest_indices(store, path: Path, *, as_of: str) -> list:
    """Indices I15 déjà téléchargés. Premier millésime, pas une réécriture."""
    _fields, rows = read_eurostat_csv(path)
    units = {_measure(row) for row in rows}
    if units != {INDEX_UNIT}:
        raise AssetError(INPUT_INVALID, "le fichier d'indices n'est pas en I15")
    identifiers = _ingest_group(
        store,
        rows=rows,
        codes=RATE_SERIES,
        dataset="prc_hicp_minr",
        unit=INDEX_UNIT,
        frequency="M",
        as_of=as_of,
        breaks=["indice déposé en 2015=100 ; la mention 2025=100 des communiqués n'est pas appliquée"],
        extra_breaks={},
    )
    return [store.get_snapshot(item) for item in identifiers]


def _energy_breaks(gaps: Sequence[dict], field: str) -> dict:
    lines = []
    for gap in gaps:
        if gap["component"] == "energy" and gap["field"] == field:
            lines.append(
                f"{gap['period']} énergie {field} : transcription {gap['transcribed']} ; "
                f"téléchargement {gap['downloaded']}"
            )
    return {"NRG": lines} if lines else {}


def _ingest_group(
    store,
    *,
    rows,
    codes,
    dataset,
    unit,
    frequency,
    as_of,
    breaks,
    extra_breaks,
) -> list:
    created = []
    for code in codes:
        selected = [row for row in rows if row["coicop18"] == code and _measure(row) == unit]
        if not selected:
            raise AssetError(INSUFFICIENT_DATA, f"série absente : {dataset} {code}")
        observations = [
            {"period": _store_period(row["TIME_PERIOD"]), "value": str(row["OBS_VALUE"])}
            for row in selected
        ]
        series_breaks = list(breaks) + list(extra_breaks.get(code, []))
        record = store.ingest(
            actor="source_data",
            source_id="eurostat",
            series_ref=f"{dataset}/{frequency}/{unit}/{code}/EA",
            frequency=frequency,
            unit=unit,
            as_of=as_of,
            observations=observations,
            quality={"gaps": [], "breaks": series_breaks, "treatments": []},
        )
        created.append(record["snapshot_id"])
    return created


def _lookup(rows: Sequence[dict], period: str, code: str) -> str:
    for row in rows:
        if row["TIME_PERIOD"] == period and row["coicop18"] == code:
            return row["OBS_VALUE"]
    raise AssetError(INSUFFICIENT_DATA, f"observation absente : {code} {period}")


def _shift(period: str, years: int, month: str | None = None) -> str:
    year = int(period[:4]) - years
    chosen = period[5:7] if month is None else month
    return f"{year:04d}-{chosen}"


def contribution_differentials(index_path: Path, weight_path: Path, contribution_path: Path) -> dict:
    """Ribe contre les contributions publiées. N'écrit ni la série ni la note."""
    _, index_rows = read_eurostat_csv(index_path)
    _, weight_rows = read_eurostat_csv(weight_path)
    _, published_rows = read_eurostat_csv(contribution_path)
    comparisons = []
    flagged = []
    max_gap = Decimal("0")
    for row in published_rows:
        if _measure(row) != CONTRIBUTION_UNIT or row["coicop18"] not in CONTRIBUTION_SERIES:
            continue
        period = row["TIME_PERIOD"]
        code = row["coicop18"]
        year = period[:4]
        calculated = ribe_annual(
            {
                "period": period,
                "weight_year": year,
                "index_item": _lookup(index_rows, period, code),
                "index_item_dec_prev": _lookup(index_rows, _shift(period, 1, "12"), code),
                "index_item_same_prev": _lookup(index_rows, _shift(period, 1), code),
                "index_item_dec_prev2": _lookup(index_rows, _shift(period, 2, "12"), code),
                "index_total_dec_prev": _lookup(index_rows, _shift(period, 1, "12"), "TOTAL"),
                "index_total_same_prev": _lookup(index_rows, _shift(period, 1), "TOTAL"),
                "index_total_dec_prev2": _lookup(index_rows, _shift(period, 2, "12"), "TOTAL"),
                "weight_this_permille": _lookup(weight_rows, year, code),
                "weight_prev_permille": _lookup(weight_rows, str(int(year) - 1), code),
            }
        )
        published = Decimal(row["OBS_VALUE"])
        gap = calculated["value"] - published
        absolute = abs(gap)
        if absolute > PUBLISHED_UNIT:
            raise AssetError(
                OUT_OF_DOMAIN,
                f"écart hors arrondi : {period} {code} {gap}",
            )
        item = {
            "period": period,
            "coicop18": code,
            "calculated": format(calculated["value"], "f"),
            "published": row["OBS_VALUE"],
            "gap": format(gap, "f"),
        }
        comparisons.append(item)
        if absolute > max_gap:
            max_gap = absolute
        if absolute > ROUNDING_HALF:
            flagged.append(item)
    if not comparisons:
        raise AssetError(INSUFFICIENT_DATA, "aucune contribution à comparer")
    return {
        "formula": "ribe_8_42",
        "comparisons": len(comparisons),
        "max_abs_gap": format(max_gap, "f"),
        "flagged": flagged,
        "rewritten": False,
    }
