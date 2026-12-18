# Rapport — base annoncée, série inchangée

Étape : citer les deux communiqués qui disent que le changement a pris effet

Résumé : les pages du 25 février 2026 et du 18 mars 2026 contiennent la phrase au passé : la classification a pris effet et la base « is also updated to 2025=100 ». Chaque phrase est un extrait, contexte de la règle de rupture. Le communiqué complet du 16 avril 2026 ne contient pas cette phrase et est refusé. La série déposée reste en I15. La règle reste candidate. Aucune fiche n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_release.py`, `tests/test_hicp_release.py`, `docs/produit/vague1-candidates.md`, `docs/produit/corpus-manquant.md`. Hors dépôt : `notes/base_annoncee_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_the_effected_base_sentence_is_context_and_the_series_stays`, 1 passé. Série du fichier : 3 passés.

Critères d'acceptation :

- Phrase présente dans les deux pages : tenu
- Page de mars sans la phrase refusée : tenu
- Série non réécrite : tenu

Pièges traités : appliquer 2025=100 ; traiter le silence de mars comme une annonce

Écarts avec la spécification : la page ne nomme pas le type `statistique`

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
