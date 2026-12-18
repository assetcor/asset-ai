# Rapport — fournisseur d'index d'un passage

Étape : faire entrer le fournisseur du modèle d'index d'un passage

Résumé : le fournisseur enregistré pour le modèle d'index d'un passage entre dans l'empreinte du paquet lorsqu'il est renseigné. L'écran de revue et la citation le montrent à côté du modèle, pour une preuve passage et pour un passage cité par un document. Un fournisseur vide, ou un modèle sans enregistrement, ne change pas le paquet sur ce point. Un autre fournisseur le change. Un fournisseur qui contient un chiffre est refusé. La dimension de l'index n'est pas affichée. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant ce fournisseur est refusée. Les passages du pilote IPCH n'ont pas de modèle d'index. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un fournisseur vide laisse le paquet inchangé ; un fournisseur renseigné le change et apparaît à l'écran et dans la citation, pour un passage de document et pour une preuve passage ; un chiffre dans le fournisseur est refusé ; un autre fournisseur le change encore ; la dimension et le texte du passage restent absents ; le retour à un fournisseur vide retrouve le paquet précédent ; ce paquet est périmé dès que le fournisseur est renseigné. Suite entière : 775 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Fournisseur d'index dans le paquet, à l'écran et dans la citation : tenu
- Fournisseur vide sans effet : tenu
- Chiffre dans le fournisseur refusé : tenu
- Dimension et texte du passage absents : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : le fournisseur du modèle pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec le fournisseur de la source ; la dimension reste hors de l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
