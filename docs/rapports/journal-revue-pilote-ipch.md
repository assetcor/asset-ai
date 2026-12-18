# Rapport — journal revue pilote IPCH

Étape : persistance des décisions humaines sur le corpus déposé (ADR-0022)

Résumé : les décisions validées par message catalogue sont appendées dans `notes/pilot_review_journal.jsonl` (`pilot_review_journal_append.py`). Au rebuild, après ouverture des revues, `replay_pilot_review_journal` applique chaque ligne si la fiche est `under_review` et l'empreinte correspond. Les `in_review` renvoyés reflètent le statut réel après rejeu. Décisions limitées à `valider`, `rejeter`, `complements` (S5.2). Aucune écriture automatique sur le corpus réel.

Fichiers créés ou modifiés : `contracts/pilot_review_journal_entry.v1.json`, `src/asset_ia/product/pilot_review_journal.py`, `src/asset_ia/product/hicp_pilot.py`, `scripts/pilot_review_journal_append.py`, `docs/decisions/ADR-0022-journal-revue-pilote-ipch.md`, `docs/produit/corpus-manquant.md`, `docs/produit/vague1-candidates.md`, `scripts/pilot_review_decision.py`.

Tests ajoutés : `tests/test_pilot_review_journal.py` (rejeu même session, empreinte périmée). Suite entière : 867 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Rejeu après rebuild sur journal fixture : tenu
- Échec empreinte périmée : tenu
- Garde-fou aucune validated pilote : inchangé
- Empreintes déposées git : inchangées dans l'étape

Pièges traités : décision perdue au rebuild suivant

Écarts avec la spécification : aucun

Points à vérifier restants : journaliser les six décisions sur le corpus ; `expires_on` si besoin

Questions : aucune

Décisions à documenter (ADR) : ADR-0022