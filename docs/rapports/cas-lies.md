# Rapport — cas liés

Étape : faire entrer les cas de référence déclarés d'une fiche liée lorsqu'ils sont posés

Résumé : les chemins des cas de référence déclarés par la fiche à l'autre bout d'une relation entrent dans l'empreinte du paquet lorsqu'ils sont posés. L'écran de revue et la citation les montrent. Une liste vide ne les compte pas. Un autre chemin le change. Un chemin qui contient des chiffres reste lisible, parce que c'est un identifiant de fichier. Une valeur qui n'est pas une liste, ou un chemin qui n'est pas un texte, est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ces cas est refusée. Seule la définition IPCH reçoit le cas de la fiche qui l'utilise. Son empreinte change. Les sept autres restent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_cas_lies_2026-11-25.json`.

Tests ajoutés : sans cas déclaré, le libellé est absent ; avec un chemin, le paquet change et le libellé est à l'écran et dans la citation ; un second chemin le change encore et les deux apparaissent dans l'ordre ; une liste vide retrouve le premier paquet ; une valeur qui n'est pas une liste est refusée ; un chemin qui n'est pas un texte est refusé ; le paquet d'avant le cas est périmé. Suite entière : 808 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Cas liés dans le paquet, à l'écran et dans la citation : tenu
- Liste vide sans ces cas : tenu
- Chemin chiffré lisible : tenu
- Valeur illisible refusée : tenu
- Seule l'empreinte de la définition IPCH mise à jour : tenu
- Aucune validation : tenu

Pièges traités : les cas de référence d'une fiche liée pouvaient changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne de cas de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
