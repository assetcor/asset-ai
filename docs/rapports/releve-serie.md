# Rapport — heure de relevé d'une série dans le paquet

Étape : faire entrer l'heure de relevé lue sur un instantané dans l'empreinte affichée

Résumé : l'heure de relevé d'une série entre dans l'empreinte du paquet, sous la forme UTC stockée. L'écran de revue et la citation la montrent à l'heure de Paris. Une heure absente ne change pas l'empreinte. Une autre heure la change. Une décision qui cite l'empreinte d'avant cette heure est refusée. Les observations de la série ne sont pas affichées. Quatorze séries ont été relevées à `2026-11-25T09:07:37+0100` et cinq à `2026-11-25T10:00:00+0100` : l'empreinte de la méthode et celle de la définition changent, et l'écran épinglé a été réécrit. Les six règles ne citent pas de série et ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une heure de relevé change l'empreinte ; une autre heure la change encore ; elle s'affiche à l'heure de Paris à l'écran et dans la citation ; l'observation de la série n'est pas affichée ; l'empreinte sans heure de relevé est périmée. Suite entière : 709 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Heure de relevé dans l'empreinte, à l'écran et dans la citation : tenu
- Heure absente sans effet sur l'empreinte : tenu
- Observations hors de l'écran : tenu
- Seules la méthode et la définition IPCH changent d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : l'empreinte de l'instantané couvre les observations et le millésime, pas l'heure de relevé

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
