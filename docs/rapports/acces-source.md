# Rapport — mode d'accès dans le paquet

Étape : faire entrer le mode d'accès lu dans le registre des sources dans l'empreinte affichée

Résumé : le mode d'accès entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un chiffre dans ce mode est refusé à l'affichage. Un mode absent ne change pas l'empreinte. Un autre mode la change. Une décision qui cite l'empreinte d'avant ce mode est refusée. Le pilote IPCH affiche trente-huit fois « manuel » et une fois « rss ». Les six fiches qui ont une preuve changent d'empreinte. Les deux règles de thème, sans preuve, restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. La note de débit du registre n'est pas affichée.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_acces_source_2026-11-25.json`.

Tests ajoutés : un mode change l'empreinte ; un autre mode la change encore ; un chiffre est refusé à l'écran ; l'empreinte sans mode est périmée. Suite entière : 728 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Mode d'accès dans l'empreinte, à l'écran et dans la citation : tenu
- Mode absent sans effet sur l'empreinte : tenu
- Seules les fiches avec preuve changent : tenu
- Aucune validation : tenu

Pièges traités : le genre de fournisseur reste dans l'empreinte ; le mode d'accès du registre peut changer sans lui

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
