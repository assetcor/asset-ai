# Rapport — journal dans orchestrateur et indicateurs 7.6

Étape : `review_journal` dans parcours surveillance ; indicateurs après append ; checklist validée en CLI

Résumé : `orchestrator_hicp_surveillance` renvoie `coverage.review_journal` (même forme que `journal_summary`). Le parcours H vérifie journal vide sur corpus sans fichier. Les indicateurs 7.6 diminuent `in_review_count` après une ligne `rejeter` journalisée. `pilot_review_decision.py` valide le fichier checklist contre le contrat avant génération du message. Aucune validation pilote.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `scripts/pilot_review_decision.py`, `tests/e2e/test_parcours_hicp_surveillance.py`, `tests/test_orchestrator.py`, `tests/test_p76_indicators.py`, `docs/produit/corpus-manquant.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : parcours H journal + task_id ; orchestrateur journal ; collect après append. Suite entière : 874 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Orchestrateur et collect alignés sur journal : tenu
- Arriéré reflète rejeu : tenu
- Empreintes déposées : inchangées dans l'étape

Pièges traités : suivi ops sans script séparé

Écarts avec la spécification : aucun

Points à vérifier restants : journaliser six décisions sur corpus réel

Questions : aucune

Décisions à documenter (ADR) : aucune