# Rapport — seuil lié

Étape : faire entrer le seuil de sources d'une fiche liée

Résumé : les sources en soutien d'une fiche liée, et le fait que le seuil KC-06 soit atteint ou non, entrent dans l'empreinte du paquet. L'écran de revue et la citation les montrent. Une autre source le change. Un identifiant de source qui contient des chiffres reste lisible, parce que c'est un identifiant. Une fiche sans source en soutien est montrée comme telle, seuil non atteint. Une valeur illisible est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ce seuil est refusée. Les quatorze relations IPCH portent ce seuil. Les huit empreintes changent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_seuil_lie_2026-11-25.json`.

Tests ajoutés : le seuil est dans le paquet, à l'écran et dans la citation, sans résoudre la dépendance ; une autre source le change ; un identifiant chiffré reste affiché ; l'absence de source en soutien est affichée, seuil non atteint ; une valeur qui n'est pas un dictionnaire est refusée ; une source qui n'est pas un texte est refusée ; le retour aux sources d'origine retrouve le premier paquet ; le paquet d'avant le changement de source est périmé. Les lectures qui comparent la relation entière incluent le seuil. Suite entière : 807 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Seuil lié dans le paquet, à l'écran et dans la citation : tenu
- Autre source, autre paquet : tenu
- Identifiant de source lisible : tenu
- Absence de source affichée : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH mises à jour : tenu
- Aucune validation : tenu

Pièges traités : le seuil de sources d'une fiche liée pouvait changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne de sources de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
