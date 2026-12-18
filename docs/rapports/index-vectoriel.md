# Rapport — index vectoriel périmé dans le paquet

Étape : faire entrer un index vectoriel périmé lu sur un passage dans l'empreinte affichée

Résumé : un index vectoriel périmé entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un index à jour, ou sans marque, ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cette marque est refusée. Une preuve qui n'est pas un passage ne porte pas cette marque. Aucun passage du pilote IPCH n'est marqué ainsi. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un index périmé change l'empreinte ; un index à jour ne la change pas ; la marque s'affiche à l'écran et dans la citation ; une preuve documentaire ne la porte pas ; l'empreinte d'avant la marque est périmée. Suite entière : 720 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Index périmé dans l'empreinte, à l'écran et dans la citation : tenu
- Index à jour sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du passage couvre le texte, pas l'état de l'index vectoriel

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
