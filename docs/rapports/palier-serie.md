# Rapport — palier du registre pour une preuve sans document

Étape : faire entrer le palier du registre quand la preuve n'a pas de document

Résumé : une preuve sans document prend le palier du registre. L'écran de revue et la citation le montrent, chiffre compris, parce que c'est un rang. Le palier déjà porté par un document reste le sien. Un autre palier de registre change l'empreinte quand le document n'en a pas. Une décision qui cite l'empreinte d'avant ce palier est refusée. Les séries du pilote IPCH affichent le palier 1. L'empreinte de la méthode et celle de la définition changent. Les quatre règles qui n'ont que des documents, et les deux règles de thème, restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_palier_serie_2026-11-25.json`.

Tests ajoutés : sans palier de document, le palier du registre tient l'empreinte ; un autre palier de registre la change ; le palier du document l'emporte ; l'empreinte d'avant est périmée. Suite entière : 736 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Palier du registre pour une preuve sans document : tenu
- Palier du document conservé : tenu
- Seules la méthode et la définition changent : tenu
- Aucune validation : tenu

Pièges traités : le palier du document était déjà dans l'empreinte ; la série n'en avait pas

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
