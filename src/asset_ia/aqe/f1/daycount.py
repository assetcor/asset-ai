"""Bases de jours. F1.1, F1-P07. La base est obligatoire."""

from __future__ import annotations

from datetime import date, timedelta

from decimal import Decimal
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, AssetError

BASES = frozenset(
    {"act_360", "act_365f", "act_act_isda", "thirty_e_360", "thirty_360_us"}
)


def parse_date(value: object, label: str) -> date:
    if isinstance(value, date) and not isinstance(value, __import__("datetime").datetime):
        return value
    if not isinstance(value, str):
        raise AssetError(INPUT_INVALID, f"{label} doit être une date ISO")
    try:
        year, month, day = value.split("-")
        return date(int(year), int(month), int(day))
    except ValueError as error:
        raise AssetError(INPUT_INVALID, f"{label} n'est pas une date ISO") from error


def actual_days(start: date, end: date) -> int:
    return (end - start).days


def year_fraction(start: date, end: date, basis: str) -> Decimal:
    if basis not in BASES:
        raise AssetError(INPUT_INVALID, f"base de jours inconnue : {basis}")
    if end < start:
        raise AssetError(INPUT_INVALID, "la date de fin précède le début")
    if start == end:
        return Decimal(0)
    if basis == "act_360":
        return Decimal(actual_days(start, end)) / Decimal(360)
    if basis == "act_365f":
        return Decimal(actual_days(start, end)) / Decimal(365)
    if basis == "act_act_isda":
        return _act_act_isda(start, end)
    y1, m1, d1 = start.year, start.month, start.day
    y2, m2, d2 = end.year, end.month, end.day
    if basis == "thirty_e_360":
        d1 = min(d1, 30)
        d2 = min(d2, 30)
    else:
        d1, d2 = _us_thirty(start, end)
    return Decimal(360 * (y2 - y1) + 30 * (m2 - m1) + (d2 - d1)) / Decimal(360)


def require_basis(value: object) -> str:
    if value is None or value == "":
        raise AssetError(AMBIGUOUS_INPUT, "base de jours non précisée")
    if not isinstance(value, str) or value not in BASES:
        raise AssetError(INPUT_INVALID, f"base de jours inconnue : {value}")
    return value


def _last_of_february(moment: date) -> bool:
    return moment.month == 2 and (moment + timedelta(days=1)).month == 3


def _us_thirty(start: date, end: date) -> tuple:
    d1, d2 = start.day, end.day
    if _last_of_february(start):
        d1 = 30
        if _last_of_february(end):
            d2 = 30
    if d1 == 31:
        d1 = 30
    if d2 == 31 and d1 >= 30:
        d2 = 30
    return d1, d2


def _act_act_isda(start: date, end: date) -> Decimal:
    total = Decimal(0)
    cursor = start
    while cursor.year < end.year:
        year_end = date(cursor.year + 1, 1, 1)
        days_in_year = 366 if _leap(cursor.year) else 365
        total += Decimal((year_end - cursor).days) / Decimal(days_in_year)
        cursor = year_end
    days_in_year = 366 if _leap(end.year) else 365
    total += Decimal((end - cursor).days) / Decimal(days_in_year)
    return total


def _leap(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def compute(inputs: dict) -> dict:
    start = parse_date(inputs.get("start"), "start")
    end = parse_date(inputs.get("end"), "end")
    basis = require_basis(inputs.get("day_basis"))
    fraction = year_fraction(start, end, basis)
    return {
        "value": fraction,
        "unit": "1",
        "day_basis": basis,
        "actual_days": str(actual_days(start, end)),
    }
