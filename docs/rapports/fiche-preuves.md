# Rapport — source des preuves à la lecture

Étape : renvoyer la source, les auteurs et la date de publication avec chaque preuve

Résumé : la fiche lue ne donne plus une preuve réduite à sa cible. Elle indique la source, les auteurs et la date de publication lus sur le document. Une preuve de méthode AQE n'a pas de source externe : les champs sont vides, pas inventés. La méthode IPCH reste non validée. L'écran de revue montrait déjà ces informations. Il n'est pas réécrit, et les empreintes ne changent pas.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une preuve documentaire renvoie Crossref et la date de publication, sans auteur inventé. La preuve de méthode IPCH n'a ni source, ni auteur, ni date. Séries relues : récupération, pilote, revue : 29 passés.

Critères d'acceptation :

- Source et date présentes pour un document : tenu
- Aucun auteur inventé : tenu
- Écran IPCH inchangé, aucune validation : tenu

Pièges traités : afficher la source à l'écran et la perdre quand on lit la fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
