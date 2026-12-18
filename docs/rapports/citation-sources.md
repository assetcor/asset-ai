# Rapport — citation des alias, de l'expiration et des sources

Étape : montrer dans la citation les alias, l'expiration et le seuil de sources déjà cités par l'empreinte

Résumé : une citation affiche les alias, l'expiration et les sources en soutien avec KC-06. Ces champs étaient déjà dans l'empreinte du paquet. Une fiche sans source dit que le seuil n'est pas atteint. Les empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la citation d'une fiche sourcée montre ses alias, une expiration absente et KC-06 atteint. Une fiche sans source montre KC-06 non atteint. Suite entière : 666 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Alias, expiration et seuil de sources lisibles dans la citation : tenu
- Empreintes inchangées : tenu
- Aucune validation : tenu

Pièges traités : citer une empreinte dont le lecteur ne voit ni les alias, ni l'expiration, ni les sources

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
