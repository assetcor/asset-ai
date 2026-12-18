# Rapport — modèle d'index d'un passage de document

Étape : faire entrer le modèle d'index d'un passage cité par une preuve document

Résumé : un passage cité par une preuve document entre déjà dans l'empreinte. Lorsque son modèle d'index est renseigné, l'identifiant entre aussi dans l'empreinte. L'écran de revue et la citation le montrent. La dimension de l'index n'entre pas et n'est pas affichée. Un modèle vide ne change pas l'empreinte. Un autre identifiant la change. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant ce modèle est refusée. La même règle vaut pour les passages de la version courante. Aucun passage du pilote IPCH n'a de modèle d'index. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un modèle vide laisse le paquet inchangé ; un modèle le change et apparaît à l'écran et dans la citation ; un autre identifiant le change encore ; la dimension reste absente ; le texte reste absent ; l'empreinte d'avant le modèle est périmée. Suite entière : 761 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Modèle d'index d'un passage de document dans le paquet, à l'écran et dans la citation : tenu
- Dimension absente du paquet et de l'affichage : tenu
- Modèle vide sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : le modèle existait déjà pour une preuve passage, pas pour la liste des passages d'un document ; la dimension reste hors du paquet

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
