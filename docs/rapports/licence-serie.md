# Rapport — licence du registre pour une preuve sans licence de document

Étape : faire entrer la licence du registre quand le document n'en porte pas une autre que libre

Résumé : une preuve dont le document est libre, ou absent, prend la licence du registre lorsqu'elle n'est pas libre. L'écran de revue et la citation la montrent. Un chiffre dans cette licence est refusé à l'affichage. Une licence libre ne change pas l'empreinte. Une autre licence la change. La licence déjà portée par le document reste la sienne. Une décision qui cite l'empreinte d'avant la licence du registre est refusée. Le nom de la variable secrète et la note de débit restent absents. Les séries du pilote IPCH viennent d'Eurostat, en licence libre. Les documents qui ne sont pas libres portent déjà leur licence. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une licence de registre change l'empreinte ; un chiffre est refusé ; la licence du document l'emporte ; le nom de variable et la note de débit restent absents ; l'empreinte d'avant est périmée. Suite entière : 737 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Licence du registre quand le document n'en porte pas : tenu
- Licence libre sans effet : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la licence du document était déjà dans l'empreinte ; une licence libre n'y entre pas

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
