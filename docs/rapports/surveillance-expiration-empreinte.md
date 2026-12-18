# Rapport — scan d'expiration avec empreinte de revue

Étape : enchaîner le scan d'expiration sur les empreintes du paquet de revue courant dans la surveillance

Résumé : avant chaque snapshot surveillance, les fiches validées ou contestées dont `expires_on` est échu sont mises en file via `scan_expiries`, avec des empreintes calculées depuis `review_packet` (relecteur validation), pas inventées. Le journal `knowledge.metrics.snapshot` peut porter `expiration_enqueued` lorsque des entrées sont créées. La fiche pilote datée sans `expires_on` reste hors scan. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche pilote n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/surveillance.py`, `src/asset_ia/governance/watch.py`, `tests/test_knowledge_surveillance_scan.py`, `tests/test_watch.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le scan refuse les empreintes absentes ; le battement surveillance journalise les expirations enfilées. Suite entière : 842 passés hors aléa intermittent sur `test_foundations`. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreintes issues du paquet de revue : tenu
- Pas de scan sans date d'expiration : tenu
- Journal des expirations enfilées : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation pilote : tenu

Pièges traités : un battement surveillance ne pouvait pas déclencher l'expiration sans faire porter les empreintes par un humain dans un message séparé

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée `ck.inflation.ea_energy_aat_neig_services_2025_2026` (fourni par l'humain, non inventé) ; la décision humaine sur les six fiches en revue, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune