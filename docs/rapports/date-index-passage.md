# Rapport — date d'enregistrement du modèle d'index

Étape : faire entrer la date d'enregistrement du modèle d'index d'un passage

Résumé : la date d'enregistrement du modèle d'index d'un passage entre dans l'empreinte du paquet lorsqu'elle est renseignée. L'écran de revue et la citation la montrent comme une date calendaire, pour une preuve passage et pour un passage cité par un document. Une date vide ne change pas le paquet sur ce point. Une autre date le change. Une valeur qui n'est pas une date calendaire est refusée. L'heure n'est pas affichée. La dimension de l'index n'est pas affichée. Le texte du passage n'est pas affiché. Une décision qui cite l'empreinte d'avant cette date est refusée. Les passages du pilote IPCH n'ont pas de modèle d'index. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une date vide laisse le paquet inchangé ; une date calendaire le change et apparaît à l'écran et dans la citation, pour un passage de document et pour une preuve passage ; une autre date le change encore ; un horodatage est refusé ; la dimension, l'heure et le texte du passage restent absents ; le retour à une date vide retrouve le paquet précédent ; ce paquet est périmé dès que la date est renseignée. Suite entière : 779 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Date d'index dans le paquet, à l'écran et dans la citation : tenu
- Date vide sans effet : tenu
- Valeur qui n'est pas une date calendaire refusée : tenu
- Dimension, heure et texte du passage absents : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la date d'enregistrement du modèle pouvait changer sans entrer dans le paquet ; un horodatage ne passe pas pour une date calendaire ; la dimension reste hors de l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
