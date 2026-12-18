# Rapport — date de vérification des conditions dans le paquet

Étape : faire entrer la date de vérification des conditions, lue dans le registre des sources, dans l'empreinte affichée

Résumé : la date de vérification des conditions entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent, chiffres compris, parce que c'est une date. Une date absente ne change pas l'empreinte. Une autre date la change. Une décision qui cite l'empreinte d'avant cette date est refusée. Le nom de la variable secrète et la note de débit restent absents. Le pilote IPCH affiche trente-neuf fois `2026-11-17`, date de calendrier du registre. Les six fiches qui ont une preuve changent d'empreinte. Les deux règles de thème, sans preuve, restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_verification_conditions_2026-11-25.json`.

Tests ajoutés : une date change l'empreinte ; une autre date la change encore ; le nom de variable et la note de débit restent absents ; l'empreinte sans cette date est périmée. Suite entière : 732 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Date dans l'empreinte, à l'écran et dans la citation : tenu
- Date absente sans effet sur l'empreinte : tenu
- Seules les fiches avec preuve changent : tenu
- Aucune validation : tenu

Pièges traités : l'adresse des conditions reste dans l'empreinte ; la date du registre est une date de calendrier, pas une heure

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
