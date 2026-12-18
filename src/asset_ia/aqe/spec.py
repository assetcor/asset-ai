"""Paquet d'une méthode AQE. Catalogue, fiche A.3."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Tuple

from asset_ia.errors import CODES, INPUT_INVALID, AssetError

Compute = Callable[[dict], dict]
Check = Callable[[dict], bool]
STATUSES = frozenset({"specifie", "implemente", "verifie"})
LEVELS = frozenset({"N1", "N2", "N3"})


@dataclass(frozen=True)
class Precondition:
    test_id: str
    blocking: bool
    failure_code: str
    description: str
    check: Check
    alternative: str = ""

    def __post_init__(self) -> None:
        if self.failure_code not in CODES:
            raise AssetError(INPUT_INVALID, f"code de précondition inconnu : {self.failure_code}")
        if not self.test_id or not self.description:
            raise AssetError(INPUT_INVALID, "précondition incomplète")


@dataclass(frozen=True)
class MethodSpec:
    method_id: str
    method_version: str
    family: str
    level: str
    question: str
    when_to_use: str
    when_not_to_use: str
    limitations: Tuple[str, ...]
    alternatives: Tuple[dict, ...]
    implementation_status: str
    preconditions: Tuple[Precondition, ...]
    compute: Compute

    def __post_init__(self) -> None:
        if not self.method_id or not self.method_version or not self.family:
            raise AssetError(INPUT_INVALID, "fiche de méthode incomplète")
        if self.level not in LEVELS:
            raise AssetError(INPUT_INVALID, "niveau de méthode inconnu")
        if self.implementation_status not in STATUSES:
            raise AssetError(INPUT_INVALID, "statut d'implémentation inconnu")
