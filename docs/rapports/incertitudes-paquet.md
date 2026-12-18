# Rapport — incertitudes dans le paquet

Étape : faire entrer des incertitudes renseignées dans l'empreinte affichée

Résumé : des incertitudes renseignées entrent dans l'empreinte du paquet, s'affichent sur l'écran de revue et dans la citation. Un texte vide n'y entre pas. Un chiffre dans ce texte est refusé à l'affichage. Une décision qui cite l'empreinte d'avant ces incertitudes est refusée. Les fiches IPCH n'ont pas d'incertitudes, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un texte vide est ignoré ; « Intervalle non chiffré » change l'empreinte et s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. Suite entière : 668 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Incertitudes renseignées dans l'empreinte, à l'écran et dans la citation : tenu
- Chiffre refusé à l'affichage : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : écrire une incertitude que l'empreinte citée ignore

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
