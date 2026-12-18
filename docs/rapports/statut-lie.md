# Rapport — statut d'une fiche liée

Étape : faire entrer le statut de la fiche liée dans l'empreinte du paquet

Résumé : le statut de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Une dépendance non validée reste non résolue, et son statut précis change quand même le paquet : en revue, contestée ou candidate ne se confondent plus. Un statut qui contient un chiffre est refusé. Une décision qui cite l'empreinte d'avant ce statut est refusée. Les huit fiches du pilote IPCH changent, parce que chacune est liée à une autre. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_statut_lie_2026-11-25.json`.

Tests ajoutés : le statut en revue apparaît à l'écran et dans la citation sans résoudre la dépendance ; un statut chiffré est refusé ; un passage à contestée change le paquet tout en laissant la dépendance non résolue ; le retour au statut précédent retrouve le paquet ; ce paquet est périmé. Suite entière : 784 passés. Le corpus réel est aligné sur le nouvel écran. Validées : aucune.

Critères d'acceptation :

- Statut lié dans le paquet, à l'écran et dans la citation : tenu
- Dépendance non résolue conservée : tenu
- Chiffre dans le statut refusé : tenu
- Écran IPCH réécrit sur les huit empreintes : tenu
- Aucune validation : tenu
- Aucun résultat chiffré affiché : tenu

Pièges traités : une fiche contestée et une fiche en revue produisaient la même empreinte tant que la dépendance n'était pas résolue

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
