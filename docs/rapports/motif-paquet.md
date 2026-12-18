# Rapport — motif de révision dans le paquet

Étape : faire entrer le motif d'une nouvelle version dans l'empreinte affichée

Résumé : un motif renseigné entre dans l'empreinte du paquet, s'affiche sur l'écran de revue et dans la citation. Un motif vide n'y entre pas. Une décision qui cite l'empreinte d'avant ce motif est refusée. Les fiches IPCH n'ont pas de motif de révision, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un motif vide est ignoré ; un motif « Précision de portée » change l'empreinte, s'affiche à l'écran et dans la citation, et rend l'empreinte précédente périmée. Suite entière : 661 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Motif renseigné dans l'empreinte, à l'écran et dans la citation : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : relire une nouvelle version sans le motif qui l'a créée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
