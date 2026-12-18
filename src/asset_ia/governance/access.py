"""Droits des composants. Module 4, section 10.2 (statut : proposé).

La lecture du pipeline Asset Play est la phrase explicite du module :
aucune lecture des autres modules. Les autres lignes suivent le texte
de la section, au niveau du préfixe quand le texte distingue les objets.
"""

from __future__ import annotations

from asset_ia.errors import PRECONDITION_FAILED, AssetError


MODULES = frozenset(
    {"asset_play", "library", "knowledge", "governance", "aqe", "source_data"}
)

_AGENT_MODULES = frozenset(MODULES - {"asset_play"})

READ_MODULES = {
    "asset_play_pipeline": frozenset({"asset_play"}),
    "source_adapter": frozenset({"governance"}),
    "investigation": _AGENT_MODULES,
    "aqe": frozenset({"knowledge", "governance"}),
    "validation": _AGENT_MODULES,
    "response": _AGENT_MODULES,
    "orchestrator": _AGENT_MODULES,
    "surveillance": _AGENT_MODULES,
    "gateway": frozenset({"governance"}),
    "source_data": frozenset({"governance"}),
}

WRITE_PREFIXES = {
    "asset_play_pipeline": ("apc-", "aps-", "apr-"),
    "source_adapter": ("doc-",),
    "investigation": ("int-", "ck.", "ipl-"),
    "orchestrator": ("run-", "man-", "skill."),
    "gateway": ("run-",),
    "aqe": ("fc-", "run-"),
    "source_data": ("fc-", "sdd-", "sds-"),
    "validation": (),
    "response": (),
    "surveillance": (),
}

RELATION_WRITERS = frozenset({"investigation", "orchestrator", "validation"})


def require_actor(actor: str) -> None:
    if actor not in READ_MODULES:
        raise AssetError(PRECONDITION_FAILED, f"composant inconnu : {actor}")


def can_read(actor: str, module: str) -> bool:
    require_actor(actor)
    return module in READ_MODULES[actor]


def can_write(actor: str, object_id: str) -> bool:
    require_actor(actor)
    return any(object_id.startswith(prefix) for prefix in WRITE_PREFIXES[actor])
