"""Partie 9.4 — contrôle de fin d'étape. 10 vérifications du guide."""

from pathlib import Path

from asset_ia.contracts import load_json, repo_root
from asset_ia.security.review import rls_gaps, secret_hits


CHECKS = (
    "Tous les livrables de l’étape existent",
    "Les critères d’acceptation passent et les tests sont versionnés",
    "Chaque piège listé a un contrôle ou un test, ou une note de non-application",
    "Aucun point « À vérifier » n’a été comblé par une hypothèse",
    "Aucun secret ni donnée de joueur dans le code, les journaux, les tests",
    "Chaque nouvelle table a son contrôle de lignes et sa politique",
    "Les migrations existantes sont intactes",
    "Les messages et enveloppes sont validés par schéma",
    "La spécification est à jour",
    "Le rapport de fin d’étape est rédigé",
)


def test_catalog_lists_ten_guide_checks():
    rows = load_json("step_close_9_4.v1.json")["items"]
    assert [item["id"] for item in rows] == list(range(1, 11))
    assert [item["check"] for item in rows] == list(CHECKS)


def test_repo_wide_secret_and_rls_gates():
    root = repo_root()
    assert secret_hits(root) == []
    assert rls_gaps(root) == []
    assert (root / "contracts" / "message.v1.json").is_file()
    assert (root / "contracts" / "result_envelope.v1.json").is_file()
    first = root / "akb" / "migrations" / "0001_gov_socle.sql"
    assert first.is_file()
    assert "enable row level security" in first.read_text(encoding="utf-8")
