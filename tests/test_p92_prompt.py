"""Partie 9.2 — gabarit de prompt d'étape."""

from asset_ia.contracts import repo_root


HEADINGS = (
    "Contexte",
    "Étape",
    "Références à lire avant d'écrire du code",
    "Tâches",
    "Contraintes",
    "Livrables et critères d'acceptation",
    "Fin d'étape",
)


def test_step_prompt_template_matches_guide_9_2():
    text = (repo_root() / "docs" / "specs" / "gabarit_prompt_etape.md").read_text(
        encoding="utf-8"
    )
    for heading in HEADINGS:
        assert heading in text, heading
    assert "Lis AGENTS.md" in text
    assert "À vérifier" in text
    assert "Ne modifie aucun fichier hors du périmètre" in text
    assert "questions restantes" in text
    assert "sk-ant-" not in text
