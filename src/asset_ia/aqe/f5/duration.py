"""Prix pied de coupon, duration de Macaulay et modifiée. F5.1–5.2.

Coupon annuel. La périodicité intra-annuelle n'est pas interpolée en silence.
"""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, OUT_OF_DOMAIN, AssetError


def _int_ge(value: object, label: str, minimum: int) -> int:
    number = int(decimal(value, label))
    if isinstance(value, bool) or Decimal(number) != decimal(value, label):
        raise AssetError(INPUT_INVALID, f"{label} doit être un entier")
    if number < minimum:
        raise AssetError(INPUT_INVALID, f"{label} < {minimum}")
    return number


def cashflows(face: Decimal, coupon_rate: Decimal, maturity: int) -> list:
    coupon = face * coupon_rate
    flows = [coupon] * maturity
    flows[-1] = flows[-1] + face
    return flows


def price(face: Decimal, coupon_rate: Decimal, yield_rate: Decimal, maturity: int) -> Decimal:
    if yield_rate <= -1:
        raise AssetError(OUT_OF_DOMAIN, "rendement <= -1")
    total = Decimal(0)
    for t, amount in enumerate(cashflows(face, coupon_rate, maturity), start=1):
        total += amount / ((1 + yield_rate) ** t)
    return total


def macaulay(face: Decimal, coupon_rate: Decimal, yield_rate: Decimal, maturity: int):
    px = price(face, coupon_rate, yield_rate, maturity)
    if px == 0:
        raise AssetError(OUT_OF_DOMAIN, "prix nul : duration indéfinie")
    weighted = Decimal(0)
    for t, amount in enumerate(cashflows(face, coupon_rate, maturity), start=1):
        weighted += Decimal(t) * amount / ((1 + yield_rate) ** t)
    return weighted / px, px


def compute_price(inputs: dict) -> dict:
    _require_annual(inputs)
    face = decimal(inputs.get("face"), "face")
    coupon_rate = decimal(inputs.get("coupon_rate"), "coupon_rate")
    yield_rate = decimal(inputs.get("ytm"), "ytm")
    maturity = _int_ge(inputs.get("maturity"), "maturity", 1)
    px = price(face, coupon_rate, yield_rate, maturity)
    return {"value": px, "unit": inputs.get("unit") or "1", "compounding": "annual"}


def compute_macaulay(inputs: dict) -> dict:
    _require_annual(inputs)
    face = decimal(inputs.get("face"), "face")
    coupon_rate = decimal(inputs.get("coupon_rate"), "coupon_rate")
    yield_rate = decimal(inputs.get("ytm"), "ytm")
    maturity = _int_ge(inputs.get("maturity"), "maturity", 1)
    mac, px = macaulay(face, coupon_rate, yield_rate, maturity)
    modified = mac / (1 + yield_rate)
    return {
        "value": mac,
        "unit": "years",
        "macaulay": format(mac, "f"),
        "modified": format(modified, "f"),
        "price": format(px, "f"),
        "compounding": "annual",
    }


def _require_annual(inputs: dict) -> None:
    freq = inputs.get("coupon_frequency")
    if freq in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "coupon_frequency obligatoire (annual pour cette version)")
    require_text(freq, "coupon_frequency", {"annual"})
