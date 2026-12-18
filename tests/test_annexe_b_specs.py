"""Annexe B — fichiers de spécification attendus dans docs/specs."""

from asset_ia.contracts import load_json, repo_root

SPECS = repo_root() / "docs" / "specs"
GUIDE = SPECS / "00_guide_maitre_annexes.md"


def test_annexe_b_expected_files_exist():
    catalog = load_json("annexe_b_specs.v1.json")
    chunk = GUIDE.read_text(encoding="utf-8").split("Annexe B", 1)[1]
    assert "Annexe C" not in GUIDE.read_text(encoding="utf-8")
    seen = []
    for row in catalog["expected"]:
        assert row["guide_name"] in chunk, row["guide_name"]
        assert row["origin"] in chunk, row["origin"]
        for name in row["files"]:
            assert name not in seen
            seen.append(name)
            path = SPECS / name
            assert path.is_file(), name
            assert path.stat().st_size > 0, name
    for extra in catalog["extras"]:
        assert extra not in seen
        assert (SPECS / extra).is_file(), extra
