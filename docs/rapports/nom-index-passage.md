# Rapport — nom du modèle d'index

Étape : faire entrer le nom du modèle d'index d'un passage lorsqu'il n'est plus son identifiant

Résumé : le nom enregistré du modèle d'index d'un passage entre dans l'empreinte du paquet lorsqu'il diffère de l'identifiant déjà affiché. L'écran de revue et la citation le montrent à côté de cet identifiant, pour une preuve passage et pour un passage cité par un document. Un nom vide, ou identique à l'identifiant, ne change pas le paquet sur ce point. Un autre nom le change. Les chiffres du nom restent affichés, parce que c'est un identifiant. La dimension de l'index n'est pas affichée. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant cet écart est refusée. Les passages du pilote IPCH n'ont pas de modèle d'index. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un nom identique à l'identifiant, ou vide, laisse le paquet inchangé ; un nom différent le change et apparaît à l'écran et dans la citation, pour un passage de document et pour une preuve passage ; un nom qui porte un chiffre reste affiché ; un autre nom le change encore ; la dimension et le texte du passage restent absents ; le retour au nom identique retrouve le paquet précédent ; ce paquet est périmé dès que le nom diverge. Suite entière : 777 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Nom d'index différent dans le paquet, à l'écran et dans la citation : tenu
- Nom identique ou vide sans effet : tenu
- Chiffres du nom affichés : tenu
- Dimension et texte du passage absents : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : le nom du modèle pouvait s'écarter de son identifiant sans entrer dans le paquet ; le libellé ne se confond pas avec l'identifiant du modèle ; la dimension reste hors de l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
