"""Enveloppe de résultat AQE. Guide, partie 6.1.

Un modèle de langage ne construit pas cette enveloppe pour y placer un chiffre.
Le constructeur refuse un flottant : les montants restent des chaînes décimales.
"""

from __future__ import annotations

from typing import Optional

from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.ids import require_id
from asset_ia.values import freeze, reject_floats


def build_envelope(
    *,
    method_id: str,
    method_version: str,
    inputs_used: list,
    assumptions: list,
    checks: list,
    warnings: list,
    limitations: list,
    alternatives: list,
    robustness: dict,
    confidence_status: dict,
    run_id: str,
    task_id: str,
    data_class: str,
    result: Optional[dict] = None,
    error: Optional[dict] = None,
    knowledge_ref: Optional[dict] = None,
    parameters_used: Optional[list] = None,
    trace: Optional[list] = None,
    manifest_id: Optional[str] = None,
) -> dict:
    if (result is None) == (error is None):
        raise AssetError(
            INPUT_INVALID,
            "une enveloppe porte un résultat ou une erreur, pas les deux et pas aucun",
        )
    require_id(run_id, "run-")
    require_id(task_id, "task-")
    if manifest_id is not None:
        require_id(manifest_id, "man-")
    for item in inputs_used:
        if not isinstance(item, dict) or "object_id" not in item:
            raise AssetError(INPUT_INVALID, "inputs_used exige object_id")
        require_id(item["object_id"])
    if knowledge_ref is not None:
        if not isinstance(knowledge_ref, dict) or "key" not in knowledge_ref:
            raise AssetError(INPUT_INVALID, "knowledge_ref exige key")
        require_id(knowledge_ref["key"], "ck.")
    if parameters_used is not None:
        for item in parameters_used:
            if not isinstance(item, dict) or "ck_key" not in item:
                raise AssetError(INPUT_INVALID, "parameters_used exige ck_key")
            require_id(item["ck_key"], "ck.")

    envelope = {
        "schema_version": "1",
        "method_id": method_id,
        "method_version": method_version,
        "inputs_used": inputs_used,
        "assumptions": assumptions,
        "checks": checks,
        "warnings": warnings,
        "limitations": limitations,
        "alternatives": alternatives,
        "robustness": robustness,
        "confidence_status": confidence_status,
        "run_id": run_id,
        "task_id": task_id,
        "data_class": data_class,
    }
    if knowledge_ref is not None:
        envelope["knowledge_ref"] = knowledge_ref
    if parameters_used is not None:
        envelope["parameters_used"] = parameters_used
    if trace is not None:
        envelope["trace"] = trace
    if manifest_id is not None:
        envelope["manifest_id"] = manifest_id
    if result is not None:
        envelope["result"] = result
    if error is not None:
        envelope["error"] = error

    frozen = freeze(envelope)
    reject_floats(frozen, "envelope")
    validate("result_envelope.v1.json", frozen)
    return frozen
