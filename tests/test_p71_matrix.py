"""Partie 7.1 — matrice de tests et de contrôles. Les trous sont déclarés."""

from pathlib import Path

from asset_ia.contracts import load_json, repo_root


EXPECTED_IDS = (
    tuple(f"T{n}" for n in range(1, 13))
    + tuple(f"T-LB-{n:02d}" for n in range(1, 17))
    + tuple(f"T-KN-{n:02d}" for n in range(1, 17))
    + tuple(f"T-GV-{n:02d}" for n in range(1, 17))
    + tuple(f"parcours-{letter}" for letter in "ABCDEFHIJKLMNOPQRSTUVWXYZ")
)


def _text(relative: str) -> str:
    return (repo_root() / relative).read_text(encoding="utf-8")


def test_matrix_lists_guide_7_1_rows_and_every_acceptance_id():
    payload = load_json("test_matrix_7_1.v1.json")
    sources = [row["source"] for row in payload["rows"]]
    assert sources == [
        "AQE",
        "Module 1",
        "Module 2",
        "Module 3",
        "Module 4",
        "Bout en bout",
    ]
    ids = payload["ids"]
    assert list(ids) == list(EXPECTED_IDS)


def test_aqe_test_folders_match_the_matrix():
    payload = load_json("test_matrix_7_1.v1.json")
    base = repo_root() / "aqe" / "tests"
    for name, expected in payload["aqe_folders"].items():
        folder = base / name
        assert folder.is_dir(), name
        files = [path for path in folder.iterdir() if path.name != ".gitkeep" and path.is_file()]
        if expected == "present":
            assert files, name
        else:
            assert files == [], name


def test_declared_coverage_is_honest():
    payload = load_json("test_matrix_7_1.v1.json")
    tests_root = repo_root() / "tests"
    src_root = repo_root() / "src"
    tests_blob = "\n".join(
        path.read_text(encoding="utf-8")
        for path in tests_root.rglob("*.py")
        if path.is_file()
    )
    src_blob = "\n".join(
        path.read_text(encoding="utf-8")
        for path in src_root.rglob("*.py")
        if path.is_file()
    )
    for ident, row in payload["ids"].items():
        status = row["status"]
        if status == "gap":
            assert row.get("note"), ident
            if ident.startswith("T-"):
                assert ident not in tests_blob, ident
            continue
        path = row["path"]
        assert Path(repo_root() / path).is_file(), ident
        if status == "test":
            if ident.startswith("parcours-"):
                assert ident.split("-", 1)[1].lower() in path
            else:
                assert ident in _text(path), ident
        elif status == "src":
            assert ident in src_blob, ident
            assert ident not in tests_blob, ident
        elif status == "file":
            assert path.startswith("tests/")
        else:
            raise AssertionError(ident)
