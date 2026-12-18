# Rapport — adresse des conditions dans le paquet

Étape : faire entrer l'adresse des conditions lue dans le registre des sources dans l'empreinte affichée

Résumé : l'adresse des conditions d'une source entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent, chiffres compris, parce que c'est un identifiant. Une adresse absente ne change pas l'empreinte. Une autre adresse la change. Une décision qui cite l'empreinte d'avant cette adresse est refusée. Le nom de la variable secrète et la note de débit restent absents. Le pilote IPCH affiche trente-huit fois l'adresse des conditions Eurostat et une fois celle de la BCE. Les six fiches qui ont une preuve changent d'empreinte. Les deux règles de thème, sans preuve, restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_conditions_source_2026-11-25.json`.

Tests ajoutés : une adresse de conditions change l'empreinte ; une autre adresse, avec un chiffre, la change encore ; le nom de variable et la note de débit restent absents ; l'empreinte sans cette adresse est périmée. Suite entière : 731 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Adresse des conditions dans l'empreinte, à l'écran et dans la citation : tenu
- Adresse absente sans effet sur l'empreinte : tenu
- Seules les fiches avec preuve changent : tenu
- Aucune validation : tenu

Pièges traités : l'adresse de la source reste dans l'empreinte ; la note de débit et le nom de variable n'y entrent pas

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
