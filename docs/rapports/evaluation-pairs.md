# Rapport — évaluation par les pairs dans le paquet

Étape : faire entrer l'évaluation par les pairs d'un document dans l'empreinte affichée

Résumé : un document évalué par les pairs entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Une évaluation absente, ou explicitement négative, ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cette évaluation est refusée. Aucun document du pilote IPCH n'est marqué ainsi : les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une évaluation par les pairs change l'empreinte, s'affiche à l'écran et dans la citation ; une valeur fausse laisse l'empreinte inchangée ; l'empreinte précédente est périmée. Suite entière : 704 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Évaluation par les pairs dans l'empreinte, à l'écran et dans la citation : tenu
- Absence ou refus sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : recopier le titre d'un communiqué aurait affiché un taux ; ce titre n'est pas repris

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
