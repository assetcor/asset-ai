# Rapport — analyse d'impact dans le paquet

Étape : faire entrer une analyse d'impact écrite dans l'empreinte affichée

Résumé : une analyse d'impact écrite entre dans l'empreinte du paquet, s'affiche sur l'écran de revue et dans la citation. Une liste vide dit qu'aucune fiche n'en dépend. L'absence d'analyse n'est pas une liste vide. Une décision qui cite l'empreinte d'avant cette analyse est refusée. Les fiches IPCH n'ont pas d'analyse d'impact, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une analyse vide change l'empreinte et affiche qu'aucune fiche n'en dépend ; une analyse avec deux fiches change encore l'empreinte, s'affiche triée à l'écran et dans la citation, et rend l'empreinte précédente périmée. Suite entière : 662 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Analyse écrite dans l'empreinte, à l'écran et dans la citation : tenu
- Liste vide distincte de l'absence d'analyse : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : valider une nouvelle version sans que l'empreinte cite l'analyse d'impact affichée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
