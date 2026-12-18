# Rapport — palier de source à la lecture

Étape : renvoyer le palier de la source avec la preuve

Résumé : la fiche lue indique le palier enregistré sur le document. Une preuve Crossref est au palier 2, celui du registre des sources. Une preuve de méthode AQE n'a pas de document : le palier reste vide. La méthode IPCH reste non validée. L'écran de revue montrait déjà le palier. Il n'est pas réécrit, et les empreintes ne changent pas.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : palier 2 pour Crossref ; palier vide pour la méthode AQE. Séries relues : récupération, pilote, revue : 12 passés.

Critères d'acceptation :

- Palier lu sur le document : tenu
- Aucun palier inventé pour la méthode : tenu
- Écran IPCH inchangé, aucune validation : tenu

Pièges traités : afficher le palier à l'écran et le perdre quand on lit la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
