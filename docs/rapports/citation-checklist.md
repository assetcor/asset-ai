# Rapport — checklist dans la citation

Étape : montrer dans la citation la checklist déjà citée par l'empreinte

Résumé : une citation affiche les sept cases de la checklist, toutes décochées. Ces cases étaient déjà dans l'empreinte du paquet. La citation n'est pas un formulaire de décision. Les empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la citation montre les sept libellés décochés et ne contient pas de case à cocher. Suite entière : 671 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Checklist décochée lisible dans la citation : tenu
- Aucune case à cocher dans la citation : tenu
- Empreintes inchangées : tenu
- Aucune validation : tenu

Pièges traités : citer une empreinte dont le lecteur ne voit pas les cases qu'elle contient

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
