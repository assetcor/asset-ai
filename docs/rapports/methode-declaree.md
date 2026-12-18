# Rapport — méthode déclarée dans le paquet

Étape : faire entrer l'identifiant et la version de méthode déclarés par une fiche dans l'empreinte affichée

Résumé : la méthode déclarée par une fiche entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent, chiffres compris, parce que ce sont un identifiant et une version. Une fiche sans méthode déclarée ne change pas l'empreinte. Une autre version la change. Une décision qui cite l'empreinte d'avant cette déclaration est refusée. Seule la fiche méthode du pilote IPCH déclare `f14.hicp.annual_contribution` `0.1`. Son empreinte change. Les sept autres restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_methode_declaree_2026-11-25.json`.

Tests ajoutés : une méthode déclarée change l'empreinte ; une autre version la change encore ; aucun taux n'est affiché ; l'empreinte sans déclaration est périmée. Suite entière : 725 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Méthode déclarée dans l'empreinte, à l'écran et dans la citation : tenu
- Fiche sans déclaration sans effet sur l'empreinte : tenu
- Seule l'empreinte de la méthode IPCH change : tenu
- Aucune validation : tenu

Pièges traités : le lien de preuve `methode_aqe` épingle la méthode liée ; la déclaration de la fiche peut en diverger

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
