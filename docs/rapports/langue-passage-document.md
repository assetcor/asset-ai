# Rapport — langue d'un passage de document

Étape : faire entrer la langue d'un passage cité par une preuve document lorsqu'elle diffère de celle du document

Résumé : un passage cité par une preuve document entre déjà dans l'empreinte. Lorsque sa langue n'est pas celle du document, elle entre aussi dans l'empreinte. L'écran de revue et la citation la montrent. Une langue identique ou vide ne change pas l'empreinte. Une autre langue la change. Une langue qui contient un chiffre est refusée. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant cet écart est refusée. La même règle vaut pour les passages de la version courante. Les passages du pilote IPCH reprennent la langue du document. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une langue identique laisse le paquet inchangé ; une langue différente le change et apparaît à l'écran et dans la citation ; une autre langue le change encore ; un chiffre dans la langue est refusé ; le texte reste absent ; le retour à la langue du document retrouve l'empreinte précédente ; l'empreinte d'avant l'écart est périmée. Suite entière : 762 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Langue différente d'un passage de document dans le paquet, à l'écran et dans la citation : tenu
- Langue identique sans effet sur l'empreinte : tenu
- Chiffre dans la langue refusé : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la langue existait déjà pour une preuve passage, pas pour la liste des passages d'un document ; une langue déjà celle du document n'est pas répétée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
