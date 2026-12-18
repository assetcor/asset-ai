"""Brouillon de note IPCH. Chiffres lus ou additionnés, jamais rédigés à la main."""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Optional, Sequence

from asset_ia.aqe.f14.contribution import sum_points
from asset_ia.errors import INSUFFICIENT_DATA, OUT_OF_DOMAIN, AssetError
from asset_ia.product.hicp_sd import (
    ADDITIVITY_REPORTED_MAX,
    CODE_TO_COMPONENT,
    CONTRIBUTION_SERIES,
    CUTOFF_MONTH,
    PUBLISHED_UNIT,
    RATE_UNIT,
    additivity_max_gap,
    classification_note,
    composition_note,
    contribution_differentials,
    eurostat_additivity,
    file_sha256,
    read_eurostat_csv,
    transcription_gaps,
)

PUBLICATION = "interne_brouillon"
PUBLISHABLE = False
CAUSALITY = "aucune"
FICHES_STATUS = "candidate"
MISSING_DOCUMENTS = (
    "BCE — Economic Bulletin, passages inflation / décomposition",
    "BCE — staff projections ou encadré inflation",
    "BCE — glossaire ou note de méthode",
    "document contraire",
    "document interne, seulement s'il existe déjà",
    "notes de publication Eurostat autres que le communiqué déjà déposé",
)

LABELS = {
    "TOTAL": "ensemble",
    "FOOD": "alimentation_alcool_tabac",
    "NRG": "energie",
    "IGD_NNRG": "biens_industriels_hors_energie",
    "SERV": "services",
}

BIENS_HORS_ENERGIE_LABEL = (
    "biens hors énergie (alimentation, alcool, tabac + biens industriels hors énergie)"
)
NON_ENERGY_LABEL = "contribution des composantes non énergétiques"


def _index(rows: Sequence[dict], period: str, code: str, unit: str) -> str:
    for row in rows:
        measure = row.get("unit") or row.get("statinfo")
        if row["TIME_PERIOD"] == period and row["coicop18"] == code and measure == unit:
            return row["OBS_VALUE"]
    raise AssetError(INSUFFICIENT_DATA, f"observation absente : {code} {period}")


def _months(start: str, end: str) -> list:
    year, month = (int(part) for part in start.split("-"))
    last_year, last_month = (int(part) for part in end.split("-"))
    found = []
    while (year, month) <= (last_year, last_month):
        found.append(f"{year:04d}-{month:02d}")
        month += 1
        if month == 13:
            month = 1
            year += 1
    return found


def _cited(path: Path, *, source: str, retrieved_on: str, kind: str, vintage: str) -> dict:
    return {
        "source": source,
        "retrieved_on": retrieved_on,
        "kind": kind,
        "vintage": vintage,
        "path": path.name,
        "content_hash": file_sha256(path.read_bytes()),
    }


def build_note(
    *,
    rates: Path,
    contributions: Path,
    weights: Path,
    index: Path,
    transcription: Path,
    retrieved_on: str,
    manual: Optional[Path] = None,
) -> dict:
    if eurostat_additivity(rates, contributions):
        raise AssetError(INSUFFICIENT_DATA, "additivité hors tolérance")
    additivity_gap = additivity_max_gap(rates, contributions)
    if additivity_gap > ADDITIVITY_REPORTED_MAX:
        raise AssetError(
            INSUFFICIENT_DATA,
            f"additivité hors 0,05 : {additivity_gap}",
        )
    differential = contribution_differentials(index, weights, contributions)
    rate_fields, rate_rows = read_eurostat_csv(rates)
    _, contribution_rows = read_eurostat_csv(contributions)
    _, weight_rows = read_eurostat_csv(weights)
    for row in rate_rows:
        if row["TIME_PERIOD"] > CUTOFF_MONTH:
            raise AssetError(OUT_OF_DOMAIN, "mois au-delà de 2026-09 refusé")
    months = []
    for period in _months("2025-01", CUTOFF_MONTH):
        rates_for = {
            LABELS[code]: _index(rate_rows, period, code, RATE_UNIT)
            for code in ("TOTAL",) + CONTRIBUTION_SERIES
        }
        points_for = {
            LABELS[code]: _index(contribution_rows, period, code, "PC_PNT")
            for code in CONTRIBUTION_SERIES
        }
        months.append(
            {
                "period": period,
                "annual_rate_pct": rates_for,
                "contribution_pp": points_for,
                "biens_hors_energie_pp": format(
                    sum_points(
                        (
                            points_for["alimentation_alcool_tabac"],
                            points_for["biens_industriels_hors_energie"],
                        )
                    ),
                    "f",
                ),
                "contribution_composantes_non_energetiques_pp": format(
                    sum_points(
                        (
                            points_for["alimentation_alcool_tabac"],
                            points_for["biens_industriels_hors_energie"],
                            points_for["services"],
                        )
                    ),
                    "f",
                ),
            }
        )
    weights_by_year = {}
    for row in weight_rows:
        if row["coicop18"] not in CODE_TO_COMPONENT:
            continue
        year = row["TIME_PERIOD"]
        if year not in ("2025", "2026"):
            continue
        weights_by_year.setdefault(year, {})[LABELS[row["coicop18"]]] = row["OBS_VALUE"]
    sources = [
        _cited(
            rates,
            source="eurostat",
            retrieved_on=retrieved_on,
            kind="taux_annuels",
            vintage="courant",
        ),
        _cited(
            contributions,
            source="eurostat",
            retrieved_on=retrieved_on,
            kind="contributions",
            vintage="courant",
        ),
        _cited(
            weights,
            source="eurostat",
            retrieved_on=retrieved_on,
            kind="poids",
            vintage="courant",
        ),
        _cited(
            index,
            source="eurostat",
            retrieved_on=retrieved_on,
            kind="indice_2015_100",
            vintage="courant",
        ),
        _cited(
            transcription,
            source="eurostat",
            retrieved_on="2026-11-23",
            kind="transcription",
            vintage="ancien",
        ),
    ]
    if manual is not None:
        sources.append(
            _cited(
                manual,
                source="eurostat",
                retrieved_on=retrieved_on,
                kind="methodologie",
                vintage="courant",
            )
        )
    return {
        "publication": PUBLICATION,
        "publishable": PUBLISHABLE,
        "question": (
            "Entre janvier 2025 et septembre 2026, quelles ont été les contributions "
            "de l'énergie, de l'alimentation-alcool-tabac, des biens industriels hors "
            "énergie et des services à l'IPCH de la zone euro ?"
        ),
        "register_mode": "descriptif",
        "causality": CAUSALITY,
        "recommendation": None,
        "october_2026": {
            "status": "absent",
            "reason": "estimation rapide provisoire ; exclu volontairement",
        },
        "geo": {
            "codes": composition_note(rate_rows)["geo_codes"],
            "composition": "EA20 jusqu'en 2025-12, EA21 depuis 2026-01",
            "rewritten": False,
        },
        "classification": {
            **classification_note(rate_fields, rate_rows),
            "label": "ECOICOP v2 / COICOP 2018",
        },
        "weight_rule": "poids 2026 non appliqués à 2025-09",
        "weights": weights_by_year,
        "aggregates": {
            "biens_hors_energie": {
                "label": BIENS_HORS_ENERGIE_LABEL,
                "parts": [
                    "alimentation_alcool_tabac",
                    "biens_industriels_hors_energie",
                ],
                "excludes": ["energie", "services"],
                "never": "biens industriels seul",
            },
            "contribution_composantes_non_energetiques": {
                "label": NON_ENERGY_LABEL,
                "parts": [
                    "alimentation_alcool_tabac",
                    "biens_industriels_hors_energie",
                    "services",
                ],
                "excludes": ["energie"],
                "not": "inflation hors énergie d'Eurostat",
            },
        },
        "months": months,
        "additivity": {
            "max_abs_gap": format(additivity_gap, "f"),
            "reported_max": format(ADDITIVITY_REPORTED_MAX, "f"),
            "passed": True,
        },
        "transcription_gaps": transcription_gaps(transcription, rates, contributions),
        "differential": {
            "formula": differential["formula"],
            "comparisons": differential["comparisons"],
            "max_abs_gap": differential["max_abs_gap"],
            "rounding_tolerance": format(PUBLISHED_UNIT, "f"),
            "flagged": differential["flagged"],
        },
        "review": {
            "fiches_validated": [],
            "fiches_status": FICHES_STATUS,
            "human_decisions_on": "2026-11-25",
        },
        "sources": sources,
        "missing_documents": list(MISSING_DOCUMENTS),
    }


def render_note(note: dict) -> str:
    if note.get("publication") != PUBLICATION or note.get("causality") != CAUSALITY:
        raise AssetError(OUT_OF_DOMAIN, "brouillon descriptif exigé")
    if note.get("recommendation") is not None:
        raise AssetError(OUT_OF_DOMAIN, "aucune recommandation dans ce brouillon")
    if note.get("publishable") is not False:
        raise AssetError(OUT_OF_DOMAIN, "brouillon non publiable exigé")
    october = note["october_2026"]
    lines = [
        "# Note IPCH zone euro — brouillon interne (non publiable)",
        "",
        note["question"],
        "",
        "Registre descriptif. Aucune causalité n'est affirmée. "
        "Aucune recommandation sur un instrument. "
        f"Octobre 2026 : {october['reason']}. "
        "Les poids 2026 ne sont pas appliqués à 2025.",
        "",
        "Composition : " + note["geo"]["composition"] + " (code déposé : "
        + ", ".join(note["geo"]["codes"])
        + ").",
        "Classification : " + note["classification"]["label"] + ". "
        + "Intitulés non réconciliés : "
        + " | ".join(note["classification"]["structure_names"])
        + ". Aucun code modifié.",
        "",
        "Additivité : somme des quatre contributions vs taux d'ensemble ; "
        f"écart max observé {note['additivity']['max_abs_gap']} "
        f"(seuil retenu {note['additivity']['reported_max']}).",
        "",
        f"Agrégat d'affichage : {BIENS_HORS_ENERGIE_LABEL}. "
        "Jamais « biens industriels » seul. "
        f"Colonne séparée : {NON_ENERGY_LABEL} "
        "(ce n'est pas l'inflation hors énergie d'Eurostat).",
        "",
        "| mois | ensemble | alim. | alim. pts | énergie | énergie pts | biens ind. | biens ind. pts | services | services pts | biens hors énergie pts | contribution des composantes non énergétiques |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for month in note["months"]:
        rate = month["annual_rate_pct"]
        point = month["contribution_pp"]
        lines.append(
            "| {period} | {total} | {food} | {food_pp} | {energy} | {energy_pp} | {goods} | {goods_pp} | {services} | {services_pp} | {biens} | {hors} |".format(
                period=month["period"],
                total=rate["ensemble"],
                food=rate["alimentation_alcool_tabac"],
                food_pp=point["alimentation_alcool_tabac"],
                energy=rate["energie"],
                energy_pp=point["energie"],
                goods=rate["biens_industriels_hors_energie"],
                goods_pp=point["biens_industriels_hors_energie"],
                services=rate["services"],
                services_pp=point["services"],
                biens=month["biens_hors_energie_pp"],
                hors=month["contribution_composantes_non_energetiques_pp"],
            )
        )
    lines.extend(["", "## Écarts signalés, non corrigés", ""])
    for gap in note["transcription_gaps"]:
        lines.append(
            "- Révision de millésime ({period} {component} {field}) : "
            "ancien millésime (transcription 2026-11-23) = {transcribed} ; "
            "valeur courante (CSV téléchargé 2026-11-25) = {downloaded}.".format(**gap)
        )
    for gap in note["differential"]["flagged"]:
        shown = format(
            Decimal(gap["calculated"]).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP),
            "f",
        )
        lines.append(
            f"- Arrondi ({gap['period']} {gap['coicop18']}) : recalcul {shown} "
            f"(valeur exacte dans le JSON) ; publié {gap['published']} ; "
            f"tolérance {note['differential']['rounding_tolerance']} par composante."
        )
    if not note["transcription_gaps"] and not note["differential"]["flagged"]:
        lines.append("Aucun écart signalé.")
    lines.extend(["", "## Citations encore absentes", ""])
    for item in note["missing_documents"]:
        lines.append(f"- {item}")
    lines.extend(
        [
            "",
            "Statut : brouillon interne, non publiable. "
            "Aucune fiche validée le "
            + note["review"]["human_decisions_on"]
            + ". Fiches encore candidates.",
            "",
        ]
    )
    return "\n".join(lines)
