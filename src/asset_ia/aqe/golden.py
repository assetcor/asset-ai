"""Cas de référence partagés. Guide 5.12 et 5.8."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Optional

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.registry import MethodRegistry, default_registry
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.hashing import fingerprint
from asset_ia.values import freeze

CASE_PREFIX = "aqe/tests/golden/"
ROOT = Path(__file__).resolve().parents[3]
GOLDEN_DIR = ROOT / "aqe" / "tests" / "golden"
TRIGGER = "reference_test_failed"


def case_hash(path: Path) -> str:
    payload = _read(path)
    return fingerprint(payload)


def resolve_case(relative: str) -> Path:
    if not relative.startswith(CASE_PREFIX) or ".." in relative:
        raise AssetError(INPUT_INVALID, "cas de référence hors aqe/tests/golden")
    name = Path(relative).name
    path = GOLDEN_DIR / name
    if path.parent != GOLDEN_DIR or not path.is_file():
        raise AssetError(PRECONDITION_FAILED, "cas de référence introuvable")
    return path


def run_case(engine: Engine, case: dict) -> dict:
    method_id = case.get("method_id")
    task_id = case.get("task_id")
    inputs = case.get("inputs")
    expected = case.get("expected")
    if not method_id or not task_id or not isinstance(inputs, dict) or not isinstance(expected, dict):
        raise AssetError(INPUT_INVALID, "cas de référence incomplet")
    envelope = engine.compute(method_id=method_id, task_id=task_id, inputs=inputs)
    passed = "result" in envelope and freeze(envelope["result"]) == freeze(expected)
    return {
        "method_id": method_id,
        "passed": passed,
        "envelope": envelope,
    }


def run_shared(
    engine: Engine,
    method_id: str,
    *,
    cases: Optional[list] = None,
    knowledge=None,
) -> list:
    rows = list(cases) if cases is not None else _discover(method_id)
    if not rows:
        raise AssetError(PRECONDITION_FAILED, "aucun cas de référence pour cette méthode")
    report = [run_case(engine, case) for case in rows]
    if any(not row["passed"] for row in report):
        _propagate_failure(engine.registry, method_id, knowledge)
    return report


def run_declared(engine: Engine, knowledge, item_id: str) -> list:
    item = knowledge._item(item_id)
    version = knowledge.versions[item["current_version_id"]]
    declared = (version.get("type_payload") or {}).get("golden_tests") or []
    if not declared:
        return []
    cases = []
    for entry in declared:
        if not isinstance(entry, dict) or "path" not in entry or "hash" not in entry:
            raise AssetError(INPUT_INVALID, "référence de cas de test incomplète")
        path = resolve_case(entry["path"])
        digest = case_hash(path)
        if digest != entry["hash"]:
            raise AssetError(PRECONDITION_FAILED, "empreinte de cas de référence incohérente")
        cases.append(_read(path))
    method_id = (version.get("type_payload") or {}).get("method_id")
    if not method_id:
        raise AssetError(PRECONDITION_FAILED, "fiche méthode sans method_id")
    return run_shared(engine, method_id, cases=cases, knowledge=knowledge)


def verify_pinned_file(entry: dict, root: Path) -> str:
    if not isinstance(entry, dict):
        raise AssetError(INPUT_INVALID, "contrôle différentiel incomplet")
    relative = entry.get("path")
    expected = entry.get("hash")
    if not isinstance(relative, str) or not isinstance(expected, str) or not expected:
        raise AssetError(INPUT_INVALID, "contrôle différentiel incomplet")
    parts = Path(relative).parts
    if not parts or relative.startswith(("/", "\\")) or ".." in parts:
        raise AssetError(INPUT_INVALID, "contrôle différentiel hors corpus")
    path = root / relative
    resolved = path.resolve()
    base = root.resolve()
    if base != resolved and base not in resolved.parents:
        raise AssetError(INPUT_INVALID, "contrôle différentiel hors corpus")
    if not path.is_file():
        raise AssetError(PRECONDITION_FAILED, "contrôle différentiel introuvable")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != expected:
        raise AssetError(PRECONDITION_FAILED, "empreinte de contrôle différentiel incohérente")
    return digest


def guard_validation(knowledge, item_id: str) -> None:
    item = knowledge._item(item_id)
    version = knowledge.versions[item["current_version_id"]]
    payload = version.get("type_payload") or {}
    differential = payload.get("differential")
    if differential:
        root = getattr(knowledge, "corpus_root", None)
        if not isinstance(root, Path):
            raise AssetError(PRECONDITION_FAILED, "contrôle différentiel introuvable")
        verify_pinned_file(differential, root)
    if item["item_type"] not in {"methode", "formule"}:
        return
    if not payload.get("golden_tests"):
        return
    registry = getattr(knowledge, "aqe_registry", None) or default_registry()
    engine = Engine(knowledge.governance, registry=registry, knowledge=knowledge)
    report = run_declared(engine, knowledge, item_id)
    if any(not row["passed"] for row in report):
        raise AssetError(
            PRECONDITION_FAILED,
            "un cas de référence échoue ; la fiche ne peut pas être validée",
        )


def _propagate_failure(registry: MethodRegistry, method_id: str, knowledge) -> None:
    registry.mark_implementation(method_id, "implemente")
    if knowledge is None:
        return
    for item in knowledge.items.values():
        if item["item_type"] not in {"methode", "formule"}:
            continue
        version = knowledge.versions[item["current_version_id"]]
        payload = version.get("type_payload") or {}
        if payload.get("method_id") != method_id:
            continue
        if item["status"] in {"validated", "contested"}:
            knowledge._mark_for_review(
                item["item_id"],
                actor="aqe",
                trigger=TRIGGER,
                packet_hash=knowledge._current_packet_hash(item["item_id"]),
            )


def _discover(method_id: str) -> list:
    found = []
    for path in sorted(GOLDEN_DIR.glob("*.json")):
        if ".mismatch." in path.name:
            continue
        payload = _read(path)
        if payload.get("method_id") == method_id:
            found.append(payload)
    return found


def _read(path: Path) -> dict:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise AssetError(PRECONDITION_FAILED, "cas de référence illisible") from error
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "cas de référence : objet JSON exigé")
    return freeze(payload)
