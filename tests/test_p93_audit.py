"""Partie 9.3 — prompt d'audit en lecture seule. Pas d'exécution de l'audit ici."""

from asset_ia.contracts import repo_root


SECTIONS = (
    "LECTURE SEULE",
    "INTROUVABLE",
    "ne devine jamais",
    "ni secrets",
    "ni données de joueurs",
    "Stack",
    "Base Supabase",
    "Rapport hebdomadaire",
    "Données externes",
    "Contrôle du 22 octobre",
    "Bancs de capital",
    "Conventions de calcul",
    "Tests existants",
)


def test_read_only_audit_prompt_matches_guide_9_3():
    text = (repo_root() / "docs" / "specs" / "gabarit_audit_lecture_seule.md").read_text(
        encoding="utf-8"
    )
    for phrase in SECTIONS:
        assert phrase in text, phrase
    assert "sans les valeurs" in text
    assert "Ne modifie aucun fichier" in text
    assert "sk-ant-" not in text
    assert "BEGIN PRIVATE KEY" not in text
    for n in range(1, 9):
        assert f"{n}." in text
