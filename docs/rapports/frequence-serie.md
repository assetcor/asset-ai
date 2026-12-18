# Rapport — fréquence d'une série dans le paquet

Étape : faire entrer la fréquence lue sur une série dans l'empreinte affichée

Résumé : la fréquence d'une série entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Un chiffre dans cette fréquence est refusé à l'affichage. Une fréquence absente ne change pas l'empreinte. Une autre fréquence la change. Une décision qui cite l'empreinte d'avant cette fréquence est refusée. Les observations de la série ne sont pas affichées. Les séries du pilote sont mensuelles (`M`) ou annuelles (`A`) : l'empreinte de la méthode et celle de la définition changent, et l'écran épinglé a été réécrit. Les six règles ne citent pas de série et ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une fréquence `M` change l'empreinte ; une fréquence `A` la change encore ; un chiffre est refusé à l'écran ; elle s'affiche à l'écran et dans la citation ; l'observation de la série n'est pas affichée ; l'empreinte sans fréquence est périmée. Suite entière : 706 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Fréquence de la série dans l'empreinte, à l'écran et dans la citation : tenu
- Fréquence absente sans effet sur l'empreinte : tenu
- Observations hors de l'écran : tenu
- Seules la méthode et la définition IPCH changent d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : l'empreinte de l'instantané couvre les observations, pas la fréquence

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
