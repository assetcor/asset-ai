"""Partie 8.2 — 100 pièges critiques. Les trous d'id sont déclarés."""

import re
from pathlib import Path

from asset_ia.contracts import load_json, repo_root


def _guide_ids() -> list:
    text = (repo_root() / "docs" / "specs" / "00_guide_maitre_p8.md").read_text(encoding="utf-8")
    chunk = text.split("8.2 Index des pièges critiques", 1)[1].split("8.3 Décisions à prendre", 1)[0]
    return re.findall(
        r"^(GV-\d{2}|F\d+-P\d{2}|T-\d{2}|S-\d{2}|M-\d{2}|A-\d{2}|R-\d{2}|AP-\d{2}|LB-\d{2}|KP-\d{2})$",
        chunk,
        re.M,
    )


def test_catalog_lists_one_hundred_guide_traps():
    ids = _guide_ids()
    catalog = load_json("traps_8_2.v1.json")
    assert len(ids) == 100
    assert [item["id"] for item in catalog["traps"]] == ids


def test_declared_trap_coverage_is_honest():
    catalog = load_json("traps_8_2.v1.json")
    tests_blob = "\n".join(
        path.read_text(encoding="utf-8")
        for path in (repo_root() / "tests").rglob("*.py")
        if path.is_file()
    )
    src_blob = "\n".join(
        path.read_text(encoding="utf-8")
        for path in (repo_root() / "src").rglob("*.py")
        if path.is_file()
    )
    for item in catalog["traps"]:
        ident = item["id"]
        status = item["status"]
        in_tests = ident in tests_blob
        in_src = ident in src_blob
        if status == "test":
            assert in_tests, ident
        elif status == "src":
            assert in_src and not in_tests, ident
        elif status == "gap":
            assert not in_tests and not in_src, ident
            assert item.get("note"), ident
        else:
            raise AssertionError(ident)
