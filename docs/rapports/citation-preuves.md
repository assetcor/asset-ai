# Rapport — citation des preuves et des contrôles

Étape : montrer dans la citation les preuves, les contrôles et la note de revue déjà cités par l'empreinte

Résumé : une citation affiche chaque preuve par son ancre stable, sa source, ses auteurs, sa date et son palier. Elle affiche les contrôles qui ont une empreinte de fichier, et la note de revue. L'identifiant généré du document n'est pas repris. Une note qui contient un chiffre est refusée. Les empreintes du paquet ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la citation montre l'ancre du document, le palier, le contrôle et la note. Elle ne contient pas l'identifiant généré. Une note avec un chiffre est refusée. Suite entière : 667 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Preuves, contrôles et note lisibles dans la citation : tenu
- Identifiant généré absent de la citation : tenu
- Empreintes du paquet inchangées : tenu
- Aucune validation : tenu

Pièges traités : citer une empreinte dont le lecteur ne voit ni les preuves ni les contrôles

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
