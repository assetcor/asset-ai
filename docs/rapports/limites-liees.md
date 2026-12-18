# Rapport — limites liées

Étape : faire entrer les limites d'une fiche liée lorsqu'elles sont posées

Résumé : les limites de la fiche à l'autre bout d'une relation entrent dans l'empreinte du paquet lorsqu'elles sont posées. L'écran de revue et la citation les montrent. Une limite vide ne change pas le paquet sur ce point. Un autre texte le change. Un chiffre dans le texte est refusé. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ces limites est refusée. Les huit fiches IPCH ont des limites. Les quatorze relations les montrent. Les huit empreintes changent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_limites_liees_2026-11-25.json`.

Tests ajoutés : une limite vide laisse le paquet inchangé ; une limite posée le change et apparaît à l'écran et dans la citation, sans résoudre la dépendance ; une autre limite le change encore ; un chiffre est refusé ; le retour à une limite vide retrouve le paquet précédent ; ce paquet est périmé dès que la limite est posée. Les lectures qui comparent la relation entière incluent les limites lorsqu'elles sont posées. Suite entière : 796 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Limites liées dans le paquet, à l'écran et dans la citation : tenu
- Limite vide sans effet : tenu
- Chiffre dans le texte refusé : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH mises à jour : tenu
- Aucune validation : tenu

Pièges traités : les limites d'une fiche liée pouvaient être posées sans entrer dans le paquet de l'autre fiche ; le libellé ne se confond pas avec les limites de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
