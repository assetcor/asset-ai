# Rapport — contrôle lié

Étape : faire entrer les contrôles d'une fiche liée lorsqu'ils sont posés

Résumé : l'empreinte d'un cas de référence déclaré, et le contrôle différentiel, de la fiche à l'autre bout d'une relation entrent dans l'empreinte du paquet lorsqu'ils sont posés. L'écran de revue et la citation montrent le chemin et l'empreinte du fichier. Une liste vide ne les compte pas. Une autre empreinte de fichier le change, même si le chemin reste le même. Un chemin ou une empreinte qui contient des chiffres reste lisible, parce que ce sont des identifiants. Une valeur illisible est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ces contrôles est refusée. Seule la définition IPCH reçoit le cas et le contrôle différentiel de la fiche qui l'utilise. Son empreinte change. Les sept autres restent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_controle_lie_2026-11-25.json`.

Tests ajoutés : sans contrôle, le libellé est absent ; avec un cas et son empreinte, le paquet change et le libellé est à l'écran et dans la citation ; une autre empreinte du même chemin le change encore ; le contrôle différentiel le change aussi ; une charge vide retrouve le premier paquet ; une empreinte qui n'est pas un texte est refusée ; un contrôle différentiel qui n'est pas un dictionnaire est refusé ; le paquet d'avant le contrôle est périmé. Suite entière : 809 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Contrôles liés dans le paquet, à l'écran et dans la citation : tenu
- Liste vide sans ces contrôles : tenu
- Autre empreinte de fichier, autre paquet : tenu
- Chemin et empreinte lisibles : tenu
- Valeur illisible refusée : tenu
- Seule l'empreinte de la définition IPCH mise à jour : tenu
- Aucune validation : tenu

Pièges traités : l'empreinte d'un cas, ou le contrôle différentiel, d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne de cas de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
