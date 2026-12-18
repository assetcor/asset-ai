"""Partie 9.6 — gabarit de rapport de fin d'étape."""

from asset_ia.contracts import repo_root


FIELDS = (
    "Étape :",
    "Résumé :",
    "Fichiers créés ou modifiés :",
    "Tests ajoutés :",
    "Critères d'acceptation :",
    "Pièges traités :",
    "Écarts avec la spécification :",
    "Points à vérifier restants :",
    "Questions :",
    "Décisions à documenter (ADR) :",
)


def test_report_template_matches_guide_9_6():
    path = repo_root() / "docs" / "specs" / "gabarit_rapport_etape.md"
    text = path.read_text(encoding="utf-8")
    for field in FIELDS:
        assert field in text, field
    agents = (repo_root() / "AGENTS.md").read_text(encoding="utf-8")
    assert "gabarit en docs/specs" in agents
    assert "sk-ant-" not in text
