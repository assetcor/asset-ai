# Rapport — alerte de rétractation dans le paquet

Étape : faire entrer une alerte de rétractation sur une preuve dans l'empreinte affichée

Résumé : une alerte de rétractation, de correction ou de retrait de version entre dans l'empreinte du paquet lorsqu'elle est posée sur le document d'une preuve. L'écran de revue et la citation la montrent. Un chiffre dans cette alerte est refusé à l'affichage. Une décision qui cite l'empreinte d'avant l'alerte est refusée. L'absence d'alerte ne change pas l'empreinte. Les documents du pilote IPCH n'ont pas d'alerte, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une rétractation change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. Suite entière : 687 passés. Le corpus réel reste aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Alerte dans l'empreinte, à l'écran et dans la citation : tenu
- Chiffre refusé à l'affichage : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : relire une preuve dont le document a été rétracté sans que l'empreinte le cite

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
