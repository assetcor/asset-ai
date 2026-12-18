# Rapport — coupure et estimation rapide d'octobre

Étape : citer l'annonce du flash, pas son taux

Résumé : la page déposée du 16 octobre 2026 dit, sous « Revisions and timetable », que la prochaine estimation rapide porte sur octobre 2026 et est prévue le 4 novembre 2026. Cette phrase est le contexte de `ck.inflation.cutoff_september_2026`. Elle ne contient pas de taux. Octobre 2026 reste exclu. La règle reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/coupure_octobre_flash_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_october_flash_schedule_is_cutoff_context_without_a_rate`, 1 passé

Critères d'acceptation :

- Phrase présente dans la page déposée : tenu
- Aucun taux dans le passage : tenu
- Octobre exclu : tenu

Pièges traités : recopier 4,0 % d'octobre ; traiter le flash comme un mois de la série

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
