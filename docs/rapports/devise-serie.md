# Rapport — devise d'une série dans le paquet

Étape : faire entrer la devise lue sur une série dans l'empreinte affichée

Résumé : la devise d'une série entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Un chiffre dans cette devise est refusé à l'affichage. Une devise absente ne change pas l'empreinte. Une autre devise la change. Une décision qui cite l'empreinte d'avant cette devise est refusée. Les observations de la série ne sont pas affichées. Aucune série du pilote IPCH ne porte de devise. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une devise `EUR` change l'empreinte ; une devise `USD` la change encore ; un chiffre est refusé à l'écran ; elle s'affiche à l'écran et dans la citation ; l'observation de la série n'est pas affichée ; l'empreinte sans devise est périmée. Suite entière : 708 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Devise de la série dans l'empreinte, à l'écran et dans la citation : tenu
- Devise absente sans effet sur l'empreinte : tenu
- Observations hors de l'écran : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'empreinte de l'instantané couvre les observations, pas la devise

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
