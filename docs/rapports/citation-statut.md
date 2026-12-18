# Rapport — statut exact dans la citation

Étape : montrer dans la citation le statut exact déjà cité par l'empreinte

Résumé : une citation affiche le statut exact, `candidate` ou `under_review`, en plus du badge « non validée » ou « validated ». Ce statut était déjà dans l'empreinte du paquet. Les empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une candidate affiche `statut candidate` et reste non validée ; après soumission, la citation affiche `statut under_review` et reste non validée. Suite entière : 670 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Statut exact lisible dans la citation : tenu
- Badge non validée conservé hors `validated` : tenu
- Empreintes inchangées : tenu
- Aucune validation : tenu

Pièges traités : citer une empreinte dont le lecteur ne distingue pas une candidate d'une fiche en revue

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
