# Rapport — message knowledge.review.decision pilote

Étape : construire un message de décision validé par le catalogue sans l'exécuter

Résumé : `pilot_review_decision_message` assemble `knowledge.review.decision` avec empreinte courante, passe `accept()` du catalogue messages, et ne dispatch pas. Les tests vérifient que la fiche reste en revue tant que le message n'est pas traité. Les huit empreintes déposées restent. Aucune fiche pilote validée dans les tests de cette étape.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/corpus-manquant.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : message catalogue aligné sur le payload ; statut inchangé sans dispatch. Suite entière : 858 passés, 1 ignoré. Validées : aucune (test rejeter non dispatché).

Critères d'acceptation :

- Message accepté par le catalogue : tenu
- Empreinte identique au payload : tenu
- Pas d'effet sans dispatch : tenu
- Aucune validation pilote dans l'étape : tenu

Pièges traités : le relecteur devait assembler message_id, task_id et sent_at à la main

Écarts avec la spécification : aucun

Points à vérifier restants : envoyer six décisions humaines ; `expires_on` si besoin

Questions : aucune

Décisions à documenter (ADR) : aucune