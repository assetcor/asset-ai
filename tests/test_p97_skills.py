"""Partie 9.7 — dix skills du guide. Fichiers existants, pas de copie de fiche."""

from asset_ia.contracts import load_json, repo_root
from asset_ia.governance.skills import RUNTIME_SKILLS, skill_path


def test_ten_guide_skills_exist_and_are_short():
    catalog = load_json("skills_9_7.v1.json")["skills"]
    assert len(catalog) == 10
    registered = {item["skill_id"]: item for item in RUNTIME_SKILLS}
    for row in catalog:
        skill_id = row["id"]
        assert skill_id in registered, skill_id
        path = skill_path(skill_id)
        assert path.is_file(), skill_id
        text = path.read_text(encoding="utf-8")
        assert f"name: {skill_id}" in text
        assert len(text.splitlines()) <= 40, skill_id
        assert "sk-ant-" not in text


def test_guide_9_7_order_matches_word():
    ids = [item["id"] for item in load_json("skills_9_7.v1.json")["skills"]
    ]
    text = (repo_root() / "docs" / "specs" / "00_guide_maitre_p9.md").read_text(
        encoding="utf-8"
    )
    chunk = text.split("9.7 Skills à créer", 1)[1]
    for skill_id in ids:
        assert skill_id in chunk, skill_id
