"""Partie 7.2 — liste de revue de sécurité. Pas de clôture V-GV-03."""

from pathlib import Path

from asset_ia.contracts import load_json, repo_root
from asset_ia.security.review import review_guide_72


ROOT = Path(__file__).resolve().parents[1]

POINTS = (
    "Toutes les tables ont le contrôle de lignes activé et une politique",
    "Aucune clé de service côté client",
    "Aucun secret dans le dépôt, les journaux, les prompts",
    "Chaque composant n’a que ses droits (moindre privilège)",
    "Le journal d’événements est append-only et chaîné",
    "La garde bloque les classes de données non autorisées",
    "Un texte lu ne déclenche aucun outil",
    "Les agents n’ont aucun accès aux tables du jeu",
    "La recherche applique les droits avant le classement",
    "Les fichiers PDF sont traités avec limites de taille et de temps",
    "Les messages sont validés par schéma",
    "Les rapports d’essai ne sont jamais exposés comme publiés",
    "Les journaux ne contiennent pas de données de joueurs",
    "Les sauvegardes existent et ont été restaurées au moins une fois",
)


def test_catalog_lists_fourteen_guide_points():
    rows = load_json("security_review_7_2.v1.json")["items"]
    assert [item["id"] for item in rows] == list(range(1, 15))
    assert [item["point"] for item in rows] == list(POINTS)
    for item in rows:
        assert item["control"]


def test_review_uses_the_catalog_and_keeps_v_gv_03_open():
    report = review_guide_72(ROOT)
    catalog = load_json("security_review_7_2.v1.json")["items"]
    assert [item["point"] for item in report["items"]] == [item["point"] for item in catalog]
    fourteen = next(item for item in report["items"] if item["id"] == 14)
    assert "V-GV-03" in fourteen["note"]
    assert (repo_root() / "src/asset_ia/backup/restore.py").is_file()
