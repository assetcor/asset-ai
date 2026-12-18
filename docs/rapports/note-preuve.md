# Rapport — note de preuve dans le paquet

Étape : faire entrer la note d'une preuve dans l'empreinte affichée

Résumé : la note d'une preuve entre dans l'empreinte du paquet lorsqu'elle est écrite. Elle s'affiche sur l'écran de revue et dans la citation. Un chiffre dans cette note est refusé à l'affichage. Une décision qui cite l'empreinte d'avant cette note est refusée. Les preuves du pilote IPCH n'ont pas de note, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une note de preuve change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. Suite entière : 681 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Note de preuve dans l'empreinte, à l'écran et dans la citation : tenu
- Chiffre refusé à l'affichage : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : annoter une preuve sans que l'empreinte le cite

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
