# Rapport — vérification des chiffres d'un fichier dans le paquet

Étape : faire entrer la vérification des chiffres d'un fichier extrait dans l'empreinte affichée

Résumé : la vérification des chiffres d'un fichier entre dans l'empreinte du paquet quand elle est positive. L'écran de revue et la citation le montrent, sans les chiffres eux-mêmes. Une vérification absente, ou explicitement négative, ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cette vérification est refusée. Aucun document du pilote IPCH n'est marqué ainsi. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une vérification positive change l'empreinte ; une vérification négative ne la change pas ; la liste des chiffres non vérifiés n'est pas affichée ; l'empreinte d'avant la vérification est périmée. Suite entière : 719 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Vérification positive dans l'empreinte, à l'écran et dans la citation : tenu
- Vérification absente ou négative sans effet sur l'empreinte : tenu
- Chiffres eux-mêmes hors de l'écran : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'empreinte du fichier est déjà dans le paquet ; la vérification des chiffres peut changer sans elle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
