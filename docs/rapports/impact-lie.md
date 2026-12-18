# Rapport — impact lié

Étape : faire entrer l'impact écrit d'une fiche liée, même lorsqu'il ne nomme aucune fiche

Résumé : l'impact écrit de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet. Une liste vide compte : elle n'est pas une clé absente. L'écran de revue et la citation montrent « aucun » ou les clés, triées. Une clé absente ne change pas le paquet sur ce point. Une autre liste le change. Une valeur qui n'est pas une liste est refusée. Les clés sont des identifiants, donc leurs chiffres restent visibles. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cet impact est refusée. Les fiches liées du pilote IPCH n'ont pas d'impact écrit. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une clé absente laisse le paquet inchangé ; une liste vide le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; une liste de clés le change encore, dans l'ordre trié ; une valeur qui n'est pas une liste est refusée ; le retrait de la clé retrouve le paquet précédent ; ce paquet est périmé dès que l'impact est écrit. Suite entière : 794 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Impact lié, liste vide comprise, dans le paquet, à l'écran et dans la citation : tenu
- Clé absente sans effet : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'impact d'une fiche liée pouvait être écrit, y compris vide, sans entrer dans le paquet ; une liste vide ne se confond pas avec une clé absente ; le libellé ne se confond pas avec l'impact de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
