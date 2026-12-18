"""Codes d'erreur typés. Une seule liste, partagée avec le schéma d'enveloppe."""

from __future__ import annotations

from typing import Optional


INPUT_INVALID = "INPUT_INVALID"
PRECONDITION_FAILED = "PRECONDITION_FAILED"
INSUFFICIENT_DATA = "INSUFFICIENT_DATA"
NON_CONVERGENCE = "NON_CONVERGENCE"
OUT_OF_DOMAIN = "OUT_OF_DOMAIN"
AMBIGUOUS_INPUT = "AMBIGUOUS_INPUT"

CODES = (
    INPUT_INVALID,
    PRECONDITION_FAILED,
    INSUFFICIENT_DATA,
    NON_CONVERGENCE,
    OUT_OF_DOMAIN,
    AMBIGUOUS_INPUT,
)


class AssetError(Exception):
    """Échec explicite. Le code appartient au vocabulaire fermé."""

    def __init__(self, code: str, cause: str, alternative: Optional[str] = None) -> None:
        if code not in CODES:
            raise ValueError(f"code d'erreur inconnu : {code}")
        if not cause:
            raise ValueError("une erreur exige une cause")
        self.code = code
        self.cause = cause
        self.alternative = alternative
        super().__init__(f"{code}: {cause}")

    def to_object(self) -> dict:
        payload = {"code": self.code, "cause": self.cause}
        if self.alternative is not None:
            payload["alternative"] = self.alternative
        return payload
