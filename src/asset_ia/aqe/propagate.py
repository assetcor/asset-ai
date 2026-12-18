"""Propagation des changements AQE ↔ fiche. Guide 5.8."""

from __future__ import annotations

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.golden import run_declared
from asset_ia.aqe.knowledge_bind import METHOD_TYPES, find_method_fiche
from asset_ia.aqe.registry import MethodRegistry, default_registry
from asset_ia.aqe.spec import MethodSpec
from asset_ia.errors import AssetError

TRIGGER = "method_version_changed"


def on_fiche_revised(knowledge, item_id: str) -> None:
    item = knowledge._item(item_id)
    if item["item_type"] not in METHOD_TYPES:
        return
    version = knowledge.versions[item["current_version_id"]]
    payload = version.get("type_payload") or {}
    method_id = payload.get("method_id")
    if not method_id:
        return
    registry = getattr(knowledge, "aqe_registry", None) or default_registry()
    if method_id not in registry:
        return
    spec = registry.get(method_id)
    registry.link(
        method_id,
        ck_key=item["canonical_key"],
        ck_version=version["version_label"],
        method_version=str(payload.get("method_version") or spec.method_version),
    )
    if not payload.get("golden_tests"):
        return
    engine = Engine(knowledge.governance, registry=registry, knowledge=knowledge)
    try:
        run_declared(engine, knowledge, item_id)
    except AssetError:
        registry.mark_implementation(method_id, "implemente")


def publish_method_version(
    registry: MethodRegistry,
    spec: MethodSpec,
    knowledge=None,
) -> MethodSpec:
    previous = registry.get(spec.method_id)
    registry.put(spec)
    if knowledge is None:
        return registry.get(spec.method_id)
    if _major(previous.method_version) == _major(spec.method_version):
        return registry.get(spec.method_id)
    found = find_method_fiche(knowledge, spec.method_id)
    if found is None:
        return registry.get(spec.method_id)
    item = found["item"]
    if item["status"] in {"validated", "contested"}:
        knowledge._mark_for_review(
            item["item_id"],
            actor="aqe",
            trigger=TRIGGER,
            packet_hash=knowledge._current_packet_hash(item["item_id"]),
        )
    return registry.get(spec.method_id)


def _major(version: str) -> str:
    text = str(version)
    return text.split(".", 1)[0]