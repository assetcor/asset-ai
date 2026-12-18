# Rapport — méthode liée

Étape : faire entrer la méthode déclarée d'une fiche liée lorsqu'elle est posée

Résumé : l'identifiant et la version de la méthode déclarée par la fiche à l'autre bout d'une relation entrent dans l'empreinte du paquet lorsqu'ils sont posés. L'écran de revue et la citation les montrent. Une méthode absente ne change pas le paquet sur ce point. Une autre version le change. Une valeur qui n'est pas un dictionnaire, ou un identifiant qui n'est pas un texte, est refusée. Les chiffres de l'identifiant et de la version restent, parce que ce sont des identifiants. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cette méthode est refusée. Seule la définition IPCH reçoit la méthode de la fiche qui l'utilise. Son empreinte change. Les sept autres restent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_methode_liee_2026-11-25.json`.

Tests ajoutés : sans méthode déclarée, le libellé est absent ; avec un identifiant et une version, le paquet change et le libellé est à l'écran et dans la citation ; une autre version le change encore ; une charge vide retrouve le premier paquet ; une valeur qui n'est pas un dictionnaire est refusée ; un identifiant qui n'est pas un texte est refusé ; le paquet d'avant la méthode est périmé. Suite entière : 806 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Méthode liée dans le paquet, à l'écran et dans la citation : tenu
- Méthode absente sans ce champ : tenu
- Valeur illisible refusée : tenu
- Identifiant et version lisibles : tenu
- Seule l'empreinte de la définition IPCH mise à jour : tenu
- Aucune validation : tenu

Pièges traités : la méthode déclarée d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne de méthode de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
