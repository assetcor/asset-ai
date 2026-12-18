# Rapport — empreinte du paquet de revue

Étape : exiger que la décision cite le paquet affiché, sans statuer

Résumé : chaque fiche de la file a une empreinte de son paquet. Une validation avec un autre paquet, par le proposant, ou avec une checklist incomplète est refusée. La fiche reste en revue. Huit empreintes sont déposées. Aucune décision n'est prise. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_paquets_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : trois refus sur la méthode du pilote, statut inchangé. `tests/test_hicp_pilot.py` : 9 passés.

Critères d'acceptation :

- Paquet périmé refusé : tenu
- Proposant refusé : tenu
- Checklist incomplète refusée : tenu

Pièges traités : valider un autre écran que celui qui est affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte du paquet

Questions : aucune

Décisions à documenter (ADR) : aucune
