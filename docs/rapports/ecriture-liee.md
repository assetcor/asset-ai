# Rapport — écriture liée

Étape : faire entrer la date d'écriture d'une fiche liée lorsqu'elle est posée

Résumé : la date d'écriture de la version à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'elle est posée. L'écran de revue et la citation la montrent à l'heure de Paris. L'heure UTC stockée ne s'affiche pas. Une date absente ne change pas le paquet sur ce point. Une autre date le change. Une valeur qui n'est pas une date est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cette date est refusée. Les quatorze relations IPCH portent cette date. Les huit empreintes changent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_ecriture_liee_2026-11-25.json`.

Tests ajoutés : la date est dans le paquet, à l'écran à l'heure de Paris et dans la citation, sans l'heure UTC et sans résoudre la dépendance ; une autre date le change et s'affiche à l'heure de Paris ; une date absente le retire ; une valeur qui n'est pas un texte est refusée ; un texte qui n'est pas une date est refusé ; le retour à l'absence retrouve ce paquet ; le paquet d'avant la date déplacée est périmé. Les lectures qui comparent la relation entière incluent la date. Suite entière : 805 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Date d'écriture liée dans le paquet, à l'écran en heure de Paris et dans la citation : tenu
- Heure UTC absente de l'écran : tenu
- Date absente sans ce champ : tenu
- Date illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH mises à jour : tenu
- Aucune validation : tenu

Pièges traités : la date d'écriture d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne d'écriture de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
