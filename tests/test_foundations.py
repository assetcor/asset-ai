from pathlib import Path

import pytest

from aqe.router import route
from asset_ia.errors import CODES, PRECONDITION_FAILED, AssetError
from asset_ia.contracts import catalog_error_codes


def test_router_refuses_without_catalog():
    with pytest.raises(AssetError) as caught:
        route("f01.interet_compose")
    assert caught.value.code == PRECONDITION_FAILED


def test_error_catalog_matches_the_closed_list():
    assert catalog_error_codes() == CODES


_SKIP_SCAN_DIRS = {".git", ".venv", "__pycache__", "node_modules"}
_SKIP_SCAN_NAMES = {".gitkeep"}


def _scan_roots(root: Path):
    yield from (
        root / "src",
        root / "agents",
        root / "aqe",
        root / "akb",
        root / "contracts",
        root / "docs",
    )
    for path in root.iterdir():
        if path.is_file():
            yield path


def _iter_repo_text_files(root: Path):
    allowed_suffixes = {".py", ".json", ".md", ".toml", ".example", ""}
    for start in _scan_roots(root):
        paths = [start] if start.is_file() else start.rglob("*")
        for path in paths:
            if not path.is_file():
                continue
            if path.name in _SKIP_SCAN_NAMES:
                continue
            if any(part in _SKIP_SCAN_DIRS for part in path.parts):
                continue
            if path.suffix not in allowed_suffixes:
                continue
            yield path


def test_repository_has_no_secret_assignment():
    root = Path(__file__).resolve().parents[1]
    needles = ("sk-ant-", "sk-proj-", "BEGIN PRIVATE KEY")
    offenders = []
    for path in _iter_repo_text_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for needle in needles:
            if needle in text:
                offenders.append(f"{path.name}: {needle}")
    assert offenders == []


def test_env_example_has_empty_values():
    for line in Path(".env.example").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        key, _, value = line.partition("=")
        assert key
        assert value == ""
