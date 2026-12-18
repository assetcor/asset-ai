# Rapport — état de santé d'une source dans le paquet

Étape : faire entrer l'état de santé lu dans le registre des sources dans l'empreinte affichée

Résumé : l'état de santé d'une source entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un chiffre dans cet état est refusé à l'affichage. Un état absent ne change pas l'empreinte. Un autre état la change. Une décision qui cite l'empreinte d'avant cet état est refusée. Le nom de la variable secrète et la note de débit restent absents. Aucune source du pilote IPCH n'a d'état de santé renseigné. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un état change l'empreinte ; un autre état la change encore ; un chiffre est refusé à l'écran ; le nom de variable et la note de débit restent absents ; l'empreinte sans état est périmée. Suite entière : 733 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- État de santé dans l'empreinte, à l'écran et dans la citation : tenu
- État absent sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la date de vérification des conditions reste dans l'empreinte ; un état non renseigné n'y entre pas

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
