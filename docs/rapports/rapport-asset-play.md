# Rapport — résolution d'un rapport Asset Play

Étape : brancher le type de preuve resté ouvert

Résumé : un lien `rapport_asset_play` se résout vers l'empreinte du rapport déposé dans l'archive. Une archive absente ou une empreinte différente est refusée. Le brouillon IPCH n'a pas d'identifiant de rapport Asset Play. Il n'est pas lié. Aucune fiche IPCH n'est validée. La fiche datée reste bloquée : `expires_on` absent.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_play_evidence.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : `test_a_deposited_play_report_resolves_and_the_fiche_stays_candidate`, `test_a_play_link_without_an_archive_is_refused`, `test_a_play_link_with_another_hash_is_refused`, 3 passés

Critères d'acceptation :

- Empreinte du rapport déposé : tenu
- Empreinte différente refusée : tenu
- Brouillon IPCH non lié : tenu

Pièges traités : présenter la note interne comme un rapport Asset Play

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
