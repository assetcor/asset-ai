# Rapport — empreinte citée sur la fiche lue

Étape : montrer l'empreinte citée par la décision, et signaler un paquet dont le contenu a changé

Résumé : la fiche lue porte l'empreinte citée lorsque la décision l'a enregistrée. Cette empreinte est celle du paquet en revue. Après la décision, le statut change, donc l'empreinte courante aussi : la citation le dit, sans signaler un écart de contenu. Si une relation est ajoutée ensuite, la fiche et la citation signalent que l'empreinte citée diffère du paquet courant. Une décision sans empreinte ne fait pas apparaître ce champ. Les fiches IPCH ne sont pas validées. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_workflow.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : empreinte citée égale à celle de la décision ; le seul changement de statut n'est pas un écart de contenu ; une relation après la décision déclenche l'avertissement. Suite entière : 649 passés.

Critères d'acceptation :

- Empreinte citée lisible : tenu
- Changement de statut distingué d'un changement de contenu : tenu
- Aucune validation IPCH : tenu

Pièges traités : prendre le changement de statut produit par la décision pour une modification du paquet

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
