# Rapport — note du modèle d'index

Étape : faire entrer la note du modèle d'index d'un passage

Résumé : la note enregistrée sur le modèle d'index d'un passage entre dans l'empreinte du paquet lorsqu'elle est renseignée. L'écran de revue et la citation la montrent, pour une preuve passage et pour un passage cité par un document. Une note vide ne change pas le paquet sur ce point. Une autre note le change. Une note qui contient un chiffre est refusée. La dimension de l'index n'est pas affichée. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant cette note est refusée. Les passages du pilote IPCH n'ont pas de modèle d'index. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une note vide laisse le paquet inchangé ; une note renseignée le change et apparaît à l'écran et dans la citation, pour un passage de document et pour une preuve passage ; un chiffre dans la note est refusé ; une autre note le change encore ; la dimension et le texte du passage restent absents ; le retour à une note vide retrouve le paquet précédent ; ce paquet est périmé dès que la note est renseignée. Suite entière : 783 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Note d'index dans le paquet, à l'écran et dans la citation : tenu
- Note vide sans effet : tenu
- Chiffre dans la note refusé : tenu
- Dimension et texte du passage absents : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la note du modèle pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la note d'une preuve ; la dimension reste hors de l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
