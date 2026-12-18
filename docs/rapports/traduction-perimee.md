# Rapport — traduction périmée dans le paquet

Étape : faire entrer une traduction anglaise périmée dans l'empreinte affichée

Résumé : une traduction anglaise marquée périmée entre dans l'empreinte du paquet, s'affiche sur l'écran de revue et dans la citation. Une traduction à jour n'y entre pas. Une décision qui cite l'empreinte d'avant ce marquage est refusée. Les fiches IPCH ont une traduction à jour, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un drapeau faux laisse l'empreinte inchangée ; un drapeau vrai la change, s'affiche à l'écran et dans la citation, et rend l'empreinte précédente périmée. Suite entière : 673 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Traduction périmée dans l'empreinte, à l'écran et dans la citation : tenu
- Traduction à jour ignorée : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : laisser un titre anglais périmé dans une empreinte qui le présente comme à jour

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
