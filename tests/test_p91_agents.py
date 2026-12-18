"""Partie 9.1 — AGENTS.md court. GV-25. ADR-0008 signé."""

from pathlib import Path

from asset_ia.contracts import repo_root


INVARIANTS = (
    "Aucun chiffre inventé",
    "Ne rien deviner",
    "Échec explicite avec codes typés",
    "Un objet publié est immuable",
    "Tout objet porte source, date, version",
    "Trois axes distincts",
    "Un agent propose ; un humain valide",
    "Messages entre agents : JSON validé par schéma",
    "Un texte lu",
    "Données de joueurs",
    "Secrets dans des variables d'environnement",
    "Dates en UTC en base",
    "Limites et conditions d'API",
    "Tout appel de modèle passe par la passerelle",
)


def test_agents_md_is_short_and_lists_fourteen_invariants():
    text = (repo_root() / "AGENTS.md").read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if line.strip()]
    assert len(lines) <= 40
    assert text.startswith("# AGENTS.md — Asset IA")
    assert "docs/specs/" in text
    assert "ne sors pas de l'étape en cours" in text
    for phrase in INVARIANTS:
        assert phrase in text, phrase
    for n in range(1, 15):
        assert f"{n}." in text
    assert "sk-ant-" not in text
    assert "BEGIN PRIVATE KEY" not in text
    assert "9.3 Prompt d’audit" not in text
