# Rapport — script pilot_review_decision

Étape : CLI JSON pour une décision de revue sur fiche under_review, sans dispatch

Résumé : `pilot_review_decision_from_corpus` rebuild le pilote, refuse les fiches hors `under_review`, et renvoie un message catalogue valide. `scripts/pilot_review_decision.py` exige `ASSET_IA_CORPUS_ROOT`, item, décision, task-id et fichier checklist JSON. Fixture `tests/fixtures/pilot_checklist_rejeter.json` pour rejets. Aucune validation automatique. Les huit empreintes déposées restent si `expires_on` est null.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `scripts/pilot_review_decision.py`, `tests/test_scripts_pilot_review.py`, `tests/fixtures/pilot_checklist_rejeter.json`, `docs/produit/corpus-manquant.md`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : refus hors revue ; message pour fiche under_review en fixture. Suite entière : 860 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Rebuild + empreinte écran par défaut : tenu
- Refus candidate hors under_review : tenu
- Pas de dispatch dans le script : tenu
- Aucune validation pilote auto : tenu

Pièges traités : risque de décider sur une fiche candidate du thème

Écarts avec la spécification : aucun

Points à vérifier restants : envoyer six décisions humaines via handle ; `expires_on` si besoin

Questions : aucune

Décisions à documenter (ADR) : aucune