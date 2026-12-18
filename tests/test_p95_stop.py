"""Partie 9.5 — l'IA s'arrête et demande. Pas de réponse inventée."""

from asset_ia.contracts import load_json


CASES = (
    (
        "Un point « À vérifier » intervient dans l’étape",
        "Quelle est la réponse, ou où la chercher ?",
    ),
    (
        "L’étape suppose une décision de la partie 8.3 non prise",
        "Quelle option retenir ?",
    ),
    (
        "La spécification est ambiguë ou contradictoire",
        "Quelle lecture est la bonne ?",
    ),
    (
        "Le code existant contredit la spécification",
        "Qui a raison, le code ou la spécification ?",
    ),
    (
        "Une API, un schéma ou une variable est introuvable",
        "Où se trouve-t-elle ?",
    ),
    (
        "Une étape demande de toucher l’application Asset Play",
        "Cette modification est-elle autorisée ?",
    ),
    (
        "Une action est irréversible (suppression, migration destructive)",
        "Confirmes-tu ?",
    ),
    (
        "Un test de référence ne se reproduit pas",
        "Le cas de référence est-il juste ?",
    ),
    (
        "Une donnée de joueur serait envoyée à un fournisseur externe",
        "Autorisation explicite ?",
    ),
)


def test_nine_stop_and_ask_cases_match_guide_9_5():
    rows = load_json("stop_and_ask_9_5.v1.json")["cases"]
    assert len(rows) == 9
    assert [(item["situation"], item["question"]) for item in rows] == list(CASES)
    ids = [item["id"] for item in rows]
    assert len(ids) == len(set(ids))
