"""Catalogue central des contrôles exécutés. GV-43 : pas de règle hors catalogue."""

from __future__ import annotations

from asset_ia.errors import INPUT_INVALID, AssetError

# Un contrôle n'existe que s'il est référencé ici (guide M4 §12).
CONTROLS = (
    {"id": "ENVELOPE", "module": "aqe", "error": "INPUT_INVALID"},
    {"id": "KC-05", "module": "knowledge", "error": "PRECONDITION_FAILED"},
    {"id": "KC-10", "module": "knowledge", "error": "PRECONDITION_FAILED"},
    {"id": "CK-LB-09", "module": "library", "error": "PRECONDITION_FAILED"},
    {"id": "CK-LB-10", "module": "library", "error": "PRECONDITION_FAILED"},
    {"id": "CK-LB-11", "module": "library", "error": "INPUT_INVALID"},
    {"id": "LB-21", "module": "library", "error": "PRECONDITION_FAILED"},
    {"id": "T-LB-12", "module": "library", "error": "PRECONDITION_FAILED"},
    {"id": "T-GV-16", "module": "governance", "error": "PRECONDITION_FAILED"},
)

CONTROL_IDS = frozenset(item["id"] for item in CONTROLS)

GATES = {
    "envelope": ("ENVELOPE",),
    "knowledge_item": ("KC-05",),
    "citation": ("CK-LB-09", "CK-LB-10", "T-LB-12"),
    "review_independence": ("KC-10", "T-GV-16"),
}


def require_controls(values) -> tuple:
    if values is None:
        return ()
    if not isinstance(values, (list, tuple)) or not values:
        raise AssetError(INPUT_INVALID, "liste de contrôles invalide")
    unknown = [item for item in values if item not in CONTROL_IDS]
    if unknown:
        raise AssetError(
            INPUT_INVALID,
            f"GV-43 : contrôle absent du catalogue : {unknown[0]}",
        )
    return tuple(values)
