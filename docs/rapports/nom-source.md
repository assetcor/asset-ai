# Rapport — nom de source dans le paquet

Étape : faire entrer le nom lu dans le registre des sources dans l'empreinte affichée

Résumé : le nom d'une source entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un chiffre dans ce nom est refusé à l'affichage. Un nom absent ne change pas l'empreinte. Un autre nom la change. Une décision qui cite l'empreinte d'avant ce nom est refusée. Le pilote IPCH affiche trente-huit fois « Eurostat » et une fois « European Central Bank ». Les six fiches qui ont une preuve changent d'empreinte. Les deux règles de thème, sans preuve, restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. La note de débit du registre n'est pas affichée.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_nom_source_2026-11-25.json`.

Tests ajoutés : un nom change l'empreinte ; un autre nom la change encore ; un chiffre est refusé à l'écran ; l'empreinte sans nom est périmée. Suite entière : 726 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Nom dans l'empreinte, à l'écran et dans la citation : tenu
- Nom absent sans effet sur l'empreinte : tenu
- Seules les fiches avec preuve changent : tenu
- Aucune validation : tenu

Pièges traités : l'identifiant `eurostat` reste dans l'empreinte ; le nom du registre peut changer sans lui

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
