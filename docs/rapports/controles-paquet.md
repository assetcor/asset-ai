# Rapport — contrôles épinglés dans le paquet

Étape : faire entrer le cas de référence et le contrôle différentiel dans l'empreinte de la méthode

Résumé : le paquet de la méthode IPCH cite l'empreinte du cas de référence et celle du fichier différentiel. Ces deux empreintes entrent dans l'empreinte du paquet. Les sept autres fiches n'ont pas ces contrôles, leurs empreintes ne changent pas. Aucun résultat chiffré n'est affiché. Aucune fiche n'est validée. L'écran épinglé a été réécrit avec la nouvelle empreinte de la méthode.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_controles_2026-11-25.json`.

Tests ajoutés : changer l'empreinte du cas change l'empreinte du paquet ; une liste de contrôles vide ne la change pas. Séries relues : revue et pilote, 21 passés. Le corpus réel a été reconstruit : une empreinte changée, les autres identiques, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Cas et différentiel visibles sur la méthode : tenu
- Seule l'empreinte de la méthode change : tenu
- Aucune validation, aucun résultat chiffré : tenu

Pièges traités : citer une empreinte de méthode qui ignore le cas et le différentiel qu'elle engage

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
