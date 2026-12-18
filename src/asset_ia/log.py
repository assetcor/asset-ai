"""Journal technique JSON. Distinct du journal d'événements du module 4.

Aucune clé secrète n'est acceptée. Les données de joueurs n'apparaissent
que comme identifiants d'objets.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional, Sequence

from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.ids import require_id


FORBIDDEN_KEYS = frozenset(
    {
        "api_key",
        "apikey",
        "secret",
        "password",
        "token",
        "authorization",
        "service_key",
        "supabase_service_key",
    }
)
LEVELS = frozenset({"debug", "info", "warning", "error"})


def log_event(
    *,
    task_id: str,
    component: str,
    level: str,
    message: str,
    run_id: Optional[str] = None,
    refs: Optional[Sequence[str]] = None,
    **extra: object,
) -> dict:
    leaked = FORBIDDEN_KEYS.intersection(extra)
    if leaked:
        raise AssetError(INPUT_INVALID, "un journal ne peut pas contenir de secret")
    if extra:
        raise AssetError(INPUT_INVALID, "champ de journal non prévu")
    require_id(task_id, "task-")
    if run_id is not None:
        require_id(run_id, "run-")
    if level not in LEVELS:
        raise AssetError(INPUT_INVALID, f"niveau de journal inconnu : {level}")
    if not component or not message:
        raise AssetError(INPUT_INVALID, "composant et message sont obligatoires")
    object_refs = [require_id(item) for item in (refs or ())]
    return {
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "task_id": task_id,
        "run_id": run_id,
        "component": component,
        "level": level,
        "message": message,
        "refs": object_refs,
    }
