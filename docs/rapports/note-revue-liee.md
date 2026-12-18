# Rapport — note de revue liée

Étape : faire entrer la note de revue d'une fiche liée lorsqu'elle est écrite

Résumé : la note de revue de la fiche à l'autre bout d'une relation entre dans l'empreinte du paquet lorsqu'elle est écrite. L'écran de revue et la citation la montrent. Une note vide ne change pas le paquet sur ce point. Une autre note le change. Un chiffre dans la note est refusé. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant cette note est refusée. La méthode IPCH porte déjà une note de revue. Cette note entre maintenant dans la relation vue par la définition. Seule l'empreinte de la définition change. L'écran déposé a été réécrit. Les sept autres empreintes restent celles de l'écran précédent. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_note_revue_liee_2026-11-25.json`.

Tests ajoutés : une note vide laisse le paquet inchangé ; une note écrite le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; une autre note le change encore ; un chiffre est refusé ; le retour à une note vide retrouve le paquet précédent ; ce paquet est périmé dès que la note est écrite. Suite entière : 795 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Note de revue liée dans le paquet, à l'écran et dans la citation : tenu
- Note vide sans effet : tenu
- Chiffre dans la note refusé : tenu
- Dépendance non résolue conservée : tenu
- Seule la définition IPCH change : tenu
- Aucune validation : tenu

Pièges traités : la note de revue d'une fiche liée pouvait être écrite sans entrer dans le paquet de l'autre fiche ; le libellé ne se confond pas avec la note de la relation ni avec la note de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
