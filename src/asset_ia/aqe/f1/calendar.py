"""Ajustement de jour ouvré. F1.1, F1-P08.

Seule la grille weekends_only est implémentée. Un calendrier de place
n'est pas inventé.
"""

from __future__ import annotations

from datetime import date, timedelta

from asset_ia.aqe.f1.daycount import parse_date
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, AssetError

CONVENTIONS = frozenset({"following", "modified_following", "preceding"})


def _weekend(moment: date) -> bool:
    return moment.weekday() >= 5


def adjust(moment: date, convention: str, calendar: str) -> date:
    if calendar != "weekends_only":
        raise AssetError(INSUFFICIENT_DATA, "calendrier de place absent du registre")
    if convention not in CONVENTIONS:
        raise AssetError(INPUT_INVALID, f"convention de jour ouvré inconnue : {convention}")
    moved = moment
    if convention in {"following", "modified_following"}:
        while _weekend(moved):
            moved += timedelta(days=1)
        if convention == "modified_following" and moved.month != moment.month:
            moved = moment
            while _weekend(moved):
                moved -= timedelta(days=1)
        return moved
    while _weekend(moved):
        moved -= timedelta(days=1)
    return moved


def compute(inputs: dict) -> dict:
    moment = parse_date(inputs.get("date"), "date")
    convention = inputs.get("convention")
    calendar = inputs.get("calendar") or "weekends_only"
    if convention is None:
        raise AssetError(INPUT_INVALID, "convention de jour ouvré obligatoire")
    adjusted = adjust(moment, convention, calendar)
    return {"value": adjusted.isoformat(), "unit": "date", "calendar": calendar}
