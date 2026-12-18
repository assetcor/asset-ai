# Rapport — empreinte courante d'une série

Étape : faire entrer l'empreinte d'une série lorsqu'elle n'est plus celle citée par la preuve

Résumé : l'empreinte courante d'une série entre dans le paquet lorsqu'elle diffère de l'empreinte citée. L'écran de revue et la citation la montrent. Une empreinte vide ou identique ne change pas le paquet sur ce point. Une autre empreinte le change. Les observations ne sont pas affichées. Une décision qui cite l'empreinte d'avant cet écart est refusée. Les séries du pilote IPCH citent encore leur empreinte d'origine. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une empreinte vide laisse le paquet inchangé ; une autre empreinte le change et apparaît à l'écran et dans la citation ; une troisième le change encore ; les observations restent absentes ; le retour à l'empreinte citée retrouve le paquet précédent ; ce paquet est périmé dès que l'empreinte diverge. Suite entière : 767 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Empreinte courante d'une série dans le paquet, à l'écran et dans la citation : tenu
- Empreinte identique ou vide sans effet : tenu
- Observations absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'ancre de la série garde l'empreinte citée ; l'empreinte enregistrée ensuite restait invisible

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
