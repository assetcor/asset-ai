# Rapport — modèle d'index inactif

Étape : faire entrer l'état inactif du modèle d'index d'un passage

Résumé : un modèle d'index inactif entre dans l'empreinte du paquet. L'écran de revue et la citation le signalent, pour une preuve passage et pour un passage cité par un document. Un modèle actif, ou sans état, ne change pas le paquet sur ce point. Un état qui n'est pas un booléen est refusé. La dimension de l'index n'est pas affichée. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant cet état est refusée. Les passages du pilote IPCH n'ont pas de modèle d'index. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un modèle actif laisse le paquet inchangé ; un modèle inactif le change et apparaît à l'écran et dans la citation, pour un passage de document et pour une preuve passage ; un état illisible est refusé ; la dimension et le texte du passage restent absents ; le retour à un modèle actif retrouve le paquet précédent ; ce paquet est périmé dès que le modèle est inactif. Suite entière : 781 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Index inactif dans le paquet, à l'écran et dans la citation : tenu
- Index actif sans effet : tenu
- État illisible refusé : tenu
- Dimension et texte du passage absents : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : un modèle pouvait être marqué inactif sans entrer dans le paquet ; le libellé ne se confond pas avec la date d'enregistrement ; la dimension reste hors de l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
