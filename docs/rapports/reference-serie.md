# Rapport — référence d'une série dans le paquet

Étape : faire entrer la référence lue sur une série dans l'empreinte affichée

Résumé : la référence d'une série entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent, chiffres compris, parce que c'est un identifiant. Une référence absente ne change pas l'empreinte. Une autre référence la change. Une décision qui cite l'empreinte d'avant cette référence est refusée. Les observations de la série ne sont pas affichées. Les dix-neuf séries déposées portent chacune leur référence : l'empreinte de la méthode et celle de la définition changent, et l'écran épinglé a été réécrit. Les six règles ne citent pas de série et ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une référence d'indice change l'empreinte ; une référence de poids la change encore ; elle s'affiche à l'écran et dans la citation ; l'observation de la série n'est pas affichée ; l'empreinte sans référence est périmée. Suite entière : 707 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Référence de la série dans l'empreinte, à l'écran et dans la citation : tenu
- Référence absente sans effet sur l'empreinte : tenu
- Observations hors de l'écran : tenu
- Seules la méthode et la définition IPCH changent d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : l'empreinte de l'instantané couvre les observations, pas la référence de série

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
