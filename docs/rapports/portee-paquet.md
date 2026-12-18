# Rapport — portée dans le paquet

Étape : faire entrer une portée renseignée dans l'empreinte affichée

Résumé : une portée renseignée entre dans l'empreinte du paquet et s'affiche à l'écran. Une portée vide n'y entre pas. Une décision qui cite l'empreinte d'avant cette portée est refusée. Les fiches IPCH n'ont pas de portée, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une portée `country=FR` change l'empreinte, une valeur vide est ignorée, et l'empreinte précédente est périmée. Suite entière : 657 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Portée renseignée dans l'empreinte : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : afficher une portée que l'empreinte citée ignore

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
