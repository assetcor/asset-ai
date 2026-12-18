"""Passerelle unique. Guide 2.9 et module 4, section 4.

Ordre : schéma, identifiants, exécution, garde de classe, alias.
Aucun fournisseur n'est contacté. Chaque tentative est une exécution
close, avec sortie vide.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

from asset_ia.contracts import load_json, validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.guard import authorize_external
from asset_ia.governance.store import Governance
from asset_ia.ids import require_id


@dataclass(frozen=True)
class ObjectInput:
    object_id: str
    data_class: str


@dataclass(frozen=True)
class GatewayRequest:
    task_id: str
    component: str
    model_alias: str
    inputs: Tuple[ObjectInput, ...]
    output_schema: dict
    skill_id: str
    skill_version: str
    task_requires_internal: bool = False
    confidential_authorized: bool = False
    player_data_authorized: bool = False


class ModelGateway:
    def __init__(self, aliases: Optional[dict] = None, governance: Optional[Governance] = None) -> None:
        self._aliases = aliases if aliases is not None else load_json("model_aliases.v1.json")
        self.governance = governance or Governance()

    def execute(self, request: GatewayRequest) -> None:
        payload = {
            "task_id": request.task_id,
            "component": request.component,
            "model_alias": request.model_alias,
            "inputs": [
                {"object_id": item.object_id, "data_class": item.data_class}
                for item in request.inputs
            ],
            "output_schema": request.output_schema,
            "skill_id": request.skill_id,
            "skill_version": request.skill_version,
        }
        validate("gateway_request.v1.json", payload)
        require_id(request.task_id, "task-")
        require_id(request.skill_id, "skill.")
        for item in request.inputs:
            require_id(item.object_id)

        run_id = self.governance.start_run(
            actor="gateway",
            task_id=request.task_id,
            component=request.component,
            inputs=[item.object_id for item in request.inputs],
            skill_id=request.skill_id,
            skill_version=request.skill_version,
            model=request.model_alias,
        )
        code = PRECONDITION_FAILED
        cause = "appel fournisseur non branché : la passerelle refuse plutôt que d'appeler un modèle"
        try:
            authorize_external(
                [item.data_class for item in request.inputs],
                task_requires_internal=request.task_requires_internal,
                confidential_authorized=request.confidential_authorized,
                player_data_authorized=request.player_data_authorized,
            )
            alias = self._aliases.get("aliases", {}).get(request.model_alias)
            if not isinstance(alias, dict):
                cause = f"alias de modèle inconnu : {request.model_alias}"
            elif alias.get("status") != "confirme" or not alias.get("model_id"):
                cause = "alias non confirmé : aucun modèle n'est appelé"
        except AssetError as error:
            code = error.code
            cause = error.cause
        self.governance.finish_run(
            run_id,
            actor="gateway",
            status="refused",
            error_code=code,
            outputs=[],
        )
        self.governance.journal.append(
            actor="gateway",
            action="external_call.blocked",
            object_id=request.inputs[0].object_id if request.inputs else None,
            details={
                "error_code": code,
                "input_ids": [item.object_id for item in request.inputs],
                "model_alias": request.model_alias,
            },
        )
        raise AssetError(code, cause)
