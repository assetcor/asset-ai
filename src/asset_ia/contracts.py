"""Chargement des contrats JSON et racine du dépôt."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

from asset_ia.errors import INPUT_INVALID, AssetError


def repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pyproject.toml").is_file():
            return candidate
    raise AssetError(INPUT_INVALID, "racine du dépôt introuvable")


def contracts_dir() -> Path:
    return repo_root() / "contracts"


@lru_cache(maxsize=None)
def load_json(name: str) -> Any:
    path = contracts_dir() / name
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate(schema_name: str, instance: Any) -> None:
    schema = load_json(schema_name)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(instance), key=lambda item: list(item.path))
    if not errors:
        return
    first = errors[0]
    location = ".".join(str(part) for part in first.path) or "(racine)"
    raise AssetError(
        INPUT_INVALID,
        f"{schema_name} : {location} : {first.message}",
    ) from first


def schema_error_codes() -> tuple:
    envelope = load_json("result_envelope.v1.json")
    return tuple(envelope["properties"]["error"]["properties"]["code"]["enum"])


def catalog_error_codes() -> tuple:
    catalog = load_json("error_codes.v1.json")
    required = ("code", "when", "response", "retry", "example")
    codes = []
    for item in catalog["codes"]:
        missing = [key for key in required if not item.get(key)]
        if missing:
            raise AssetError(
                INPUT_INVALID,
                f"code d'erreur incomplet : {item.get('code')} {missing}",
            )
        codes.append(item["code"])
    return tuple(codes)


def assert_error_codes_aligned() -> None:
    schema_codes = schema_error_codes()
    catalog_codes = catalog_error_codes()
    if schema_codes != catalog_codes:
        raise AssetError(
            INPUT_INVALID,
            "les codes d'erreur du schéma et du catalogue divergent",
        )


assert_error_codes_aligned()


__all__ = [
    "assert_error_codes_aligned",
    "catalog_error_codes",
    "load_json",
    "repo_root",
    "schema_error_codes",
    "validate",
]
