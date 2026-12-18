# Rapport — avis divergent dans le paquet

Étape : faire entrer l'avis divergent dans l'empreinte affichée

Résumé : un avis divergent entre dans l'empreinte du paquet lorsqu'il est écrit. Il s'affiche sur l'écran de revue et dans la citation. Un chiffre dans cet avis est refusé à l'affichage. Une décision qui cite l'empreinte d'avant cet avis est refusée. La décision qui écrit l'avis n'est pas signalée comme un écart de contenu. Les fiches IPCH n'ont pas cet avis, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_workflow.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un avis divergent change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. La validation déjà testée, qui écrit un avis, ne signale pas un écart de contenu. Suite entière : 679 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Avis divergent dans l'empreinte, à l'écran et dans la citation : tenu
- Chiffre refusé à l'affichage : tenu
- Pas de faux écart de contenu après la décision : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : statuer sur une fiche sans que l'empreinte suivante cite l'avis divergent

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
