# Rapport — index vectoriel d'un passage de document

Étape : faire entrer un index vectoriel périmé sur un passage cité par une preuve document

Résumé : un passage cité par une preuve document entre déjà dans l'empreinte. Lorsque son index vectoriel est périmé, ce fait entre aussi dans l'empreinte. L'écran de revue et la citation le disent. Un index qui n'est pas périmé ne change pas l'empreinte. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant ce constat est refusée. La même règle vaut pour les passages de la version courante. Aucun passage du pilote IPCH n'a d'index périmé. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un index non périmé laisse le paquet inchangé ; un index périmé le change et apparaît à l'écran et dans la citation ; le texte reste absent ; le retour à un index non périmé retrouve l'empreinte précédente ; l'empreinte d'avant le constat est périmée. Suite entière : 760 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Index périmé d'un passage de document dans le paquet, à l'écran et dans la citation : tenu
- Index non périmé sans effet sur l'empreinte : tenu
- Texte du passage absent de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : le constat existait déjà pour une preuve passage, pas pour la liste des passages d'un document ; un drapeau faux n'est pas répété

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
