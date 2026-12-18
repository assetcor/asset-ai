# Rapport — adresse de source dans le paquet

Étape : faire entrer l'adresse lue dans le registre des sources dans l'empreinte affichée

Résumé : l'adresse d'une source entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent, chiffres compris, parce que c'est un identifiant. Une adresse absente ne change pas l'empreinte. Une autre adresse la change. Une décision qui cite l'empreinte d'avant cette adresse est refusée. Le pilote IPCH affiche trente-huit fois l'adresse Eurostat et une fois l'adresse BCE. Les six fiches qui ont une preuve changent d'empreinte. Les deux règles de thème, sans preuve, restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. La note de débit du registre n'est pas affichée.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_adresse_source_2026-11-25.json`.

Tests ajoutés : une adresse change l'empreinte ; une autre adresse, avec un chiffre, la change encore ; aucun taux n'est affiché ; l'empreinte sans adresse est périmée. Suite entière : 729 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Adresse dans l'empreinte, à l'écran et dans la citation : tenu
- Adresse absente sans effet sur l'empreinte : tenu
- Seules les fiches avec preuve changent : tenu
- Aucune validation : tenu

Pièges traités : le mode d'accès reste dans l'empreinte ; l'adresse du registre peut changer sans lui

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
