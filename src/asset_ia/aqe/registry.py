"""Registre des méthodes. Une fiche absente est un refus, pas un choix libre."""

from __future__ import annotations

from dataclasses import replace
from typing import Dict, Optional

from asset_ia.aqe.spec import STATUSES, MethodSpec
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError


class MethodRegistry:
    def __init__(self) -> None:
        self._methods: Dict[str, MethodSpec] = {}
        self._status: Dict[str, str] = {}
        self._links: Dict[str, dict] = {}

    def register(self, spec: MethodSpec) -> None:
        if spec.method_id in self._methods:
            raise AssetError(INPUT_INVALID, f"méthode déjà enregistrée : {spec.method_id}")
        self._methods[spec.method_id] = spec

    def get(self, method_id: str) -> MethodSpec:
        spec = self._methods.get(method_id)
        if spec is None:
            raise AssetError(PRECONDITION_FAILED, f"méthode absente du registre : {method_id}")
        override = self._status.get(method_id)
        if override is None:
            return spec
        return replace(spec, implementation_status=override)

    def mark_implementation(self, method_id: str, status: str) -> MethodSpec:
        if status not in STATUSES:
            raise AssetError(INPUT_INVALID, "statut d'implémentation inconnu")
        self.get(method_id)
        self._status[method_id] = status
        return self.get(method_id)

    def clone(self) -> "MethodRegistry":
        copy = MethodRegistry()
        copy._methods = dict(self._methods)
        copy._status = dict(self._status)
        copy._links = {key: dict(row) for key, row in self._links.items()}
        return copy

    def put(self, spec: MethodSpec) -> MethodSpec:
        if spec.method_id not in self._methods:
            raise AssetError(PRECONDITION_FAILED, f"méthode absente du registre : {spec.method_id}")
        self._methods[spec.method_id] = spec
        self._status.pop(spec.method_id, None)
        return self.get(spec.method_id)

    def link(
        self,
        method_id: str,
        *,
        ck_key: str,
        ck_version: str,
        method_version: str,
    ) -> dict:
        self.get(method_id)
        row = {
            "method_id": method_id,
            "ck_key": ck_key,
            "ck_version": ck_version,
            "method_version": method_version,
        }
        self._links[method_id] = row
        return dict(row)

    def correspondence(self, method_id: str) -> dict:
        row = self._links.get(method_id)
        if row is None:
            raise AssetError(PRECONDITION_FAILED, "correspondance méthode-fiche absente")
        return dict(row)

    def __contains__(self, method_id: object) -> bool:
        return method_id in self._methods


_DEFAULT: Optional[MethodRegistry] = None


def default_registry() -> MethodRegistry:
    global _DEFAULT
    if _DEFAULT is None:
        from asset_ia.aqe.methods.f1 import SPECS as f1_specs
        from asset_ia.aqe.methods.f2 import SPECS as f2_specs
        from asset_ia.aqe.methods.f3 import SPECS as f3_specs
        from asset_ia.aqe.methods.f4 import SPECS as f4_specs
        from asset_ia.aqe.methods.f5 import SPECS as f5_specs
        from asset_ia.aqe.methods.f9 import SPECS as f9_specs
        from asset_ia.aqe.methods.f10 import SPECS as f10_specs
        from asset_ia.aqe.methods.f12 import SPECS as f12_specs
        from asset_ia.aqe.methods.f13 import SPECS as f13_specs
        from asset_ia.aqe.methods.f14 import SPECS as f14_specs
        from asset_ia.aqe.methods.f19 import SPECS as f19_specs
        from asset_ia.aqe.methods.f20 import SPECS as f20_specs
        from asset_ia.aqe.methods.identity import spec as identity

        registry = MethodRegistry()
        registry.register(identity)
        for group in (
            f1_specs,
            f2_specs,
            f3_specs,
            f4_specs,
            f5_specs,
            f9_specs,
            f10_specs,
            f12_specs,
            f13_specs,
            f14_specs,
            f19_specs,
            f20_specs,
        ):
            for spec in group:
                registry.register(spec)
        _DEFAULT = registry
    return _DEFAULT
