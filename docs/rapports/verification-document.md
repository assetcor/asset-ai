# Rapport — vérification du document dans le paquet

Étape : faire entrer une vérification du document plus avancée que l'import dans l'empreinte affichée

Résumé : un statut de vérification autre que `importe_non_verifie` entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un chiffre dans ce statut est refusé à l'affichage. Une décision qui cite l'empreinte d'avant ce statut est refusée. L'import non vérifié ne change pas l'empreinte. Les documents du pilote IPCH restent à l'import, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un contenu vérifié change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. Suite entière : 688 passés. Le corpus réel reste aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Vérification avancée dans l'empreinte, à l'écran et dans la citation : tenu
- Import non vérifié sans effet sur l'empreinte : tenu
- Chiffre refusé à l'affichage : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : relire une preuve dont le document a été vérifié sans que l'empreinte le cite

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
