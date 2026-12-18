# Rapport — dernier succès d'une source dans le paquet

Étape : faire entrer l'instant du dernier succès lu dans le registre des sources dans l'empreinte affichée

Résumé : le dernier succès d'une source entre dans l'empreinte du paquet. L'empreinte garde l'instant UTC. L'écran de revue et la citation le montrent à l'heure de Paris. Un instant absent ne change pas l'empreinte. Un autre instant la change. Une décision qui cite l'empreinte d'avant cet instant est refusée. Le nom de la variable secrète et la note de débit restent absents. Aucune source du pilote IPCH n'a de dernier succès renseigné. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un instant change l'empreinte ; un autre instant la change encore ; l'écran montre l'heure de Paris ; le nom de variable et la note de débit restent absents ; l'empreinte sans instant est périmée. Suite entière : 734 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Dernier succès dans l'empreinte, à l'écran et dans la citation : tenu
- Instant absent sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'état de santé reste dans l'empreinte ; l'instant stocké est UTC et l'écran le montre à Paris

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
