# Rapport — citation lisible

Étape : montrer dans la citation le type, les titres, le niveau, le proposant et le relecteur déjà cités par l'empreinte

Résumé : une citation affiche le type, le titre français, le titre anglais, le niveau, le proposant et le relecteur. Ces champs étaient déjà dans l'empreinte du paquet. Les empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la citation d'une fiche en revue montre `type definition`, `niveau leger`, les deux titres, le proposant `investigation` et le relecteur `validation`. Suite entière : 663 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Citation lisible pour le type, les titres, le niveau et les acteurs : tenu
- Empreintes inchangées : tenu
- Aucune validation : tenu

Pièges traités : citer une empreinte dont le lecteur ne voit pas le type ni les titres

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
