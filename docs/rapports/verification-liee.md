# Rapport — vérification liée

Étape : faire entrer la date de vérification d'une fiche liée lorsqu'elle est posée

Résumé : la date de vérification de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'elle est posée. L'écran de revue et la citation la montrent comme une date calendaire. Une date vide ne change pas le paquet sur ce point. Une autre date le change. Une valeur qui n'est pas une date calendaire est refusée. L'heure n'est pas affichée. Une décision qui cite l'empreinte d'avant cette date est refusée. Les fiches liées du pilote IPCH n'ont pas de date de vérification. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une date vide laisse le paquet inchangé ; une date calendaire le change et apparaît à l'écran et dans la citation ; un horodatage est refusé ; une autre date le change encore ; l'heure reste absente ; le retour à une date vide retrouve le paquet précédent ; ce paquet est périmé dès que la date est posée. Suite entière : 787 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Date de vérification liée dans le paquet, à l'écran et dans la citation : tenu
- Date vide sans effet : tenu
- Valeur qui n'est pas une date calendaire refusée : tenu
- Heure absente de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la date de vérification d'une fiche liée pouvait être posée sans entrer dans le paquet ; un horodatage ne passe pas pour une date calendaire

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
