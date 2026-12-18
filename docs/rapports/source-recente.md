# Rapport — source plus récente dans le paquet

Étape : faire entrer une source plus récente que la version citée dans l'empreinte affichée

Résumé : une source plus récente entre dans l'empreinte du paquet, s'affiche sur l'écran de revue et dans la citation. L'affichage nomme la version citée et la version courante. Une décision qui cite l'empreinte d'avant cette marque est refusée. Les fiches IPCH n'ont pas cette marque, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une source plus récente change l'empreinte, s'affiche à l'écran et dans la citation, et rend l'empreinte précédente périmée. Suite entière : 676 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Source plus récente dans l'empreinte, à l'écran et dans la citation : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : relire une fiche dont la source a avancé sans que l'empreinte le cite

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
