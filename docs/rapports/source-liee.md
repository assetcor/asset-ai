# Rapport — source liée

Étape : faire entrer un signal de source plus récente sur une fiche liée

Résumé : un signal de source plus récente sur la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'il est posé. L'écran de revue et la citation montrent la version citée et la version courante. L'identifiant du document entre dans l'empreinte, mais il n'est pas affiché. Un signal vide ne change pas le paquet sur ce point. Une autre version courante le change. Une valeur qui n'est pas un dictionnaire, ou une version qui n'est pas un texte, est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce signal est refusée. Aucune fiche IPCH n'a ce signal. Les huit empreintes restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : sans signal, le libellé est absent ; un signal vide ne change pas le paquet ; un signal le change, à l'écran et dans la citation, sans l'identifiant du document et sans résoudre la dépendance ; une autre version courante le change et reste lisible ; le retour au vide retrouve le premier paquet ; une valeur qui n'est pas un dictionnaire est refusée ; une version qui n'est pas un texte est refusée ; le paquet d'avant le signal est périmé. Suite entière : 812 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Source liée dans le paquet, à l'écran et dans la citation : tenu
- Identifiant du document hors de l'écran : tenu
- Signal vide sans ce champ : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : un signal de source plus récente sur une fiche liée pouvait changer sans entrer dans le paquet ; l'identifiant du document n'est pas affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
