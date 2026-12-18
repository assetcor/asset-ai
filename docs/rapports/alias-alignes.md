# Rapport — alias alignés

Étape : refuser une traduction non marquée et un alias qui porte la clé d'une autre fiche

Résumé : un alias anglais ne peut pas être enregistré comme canonique. Un second alias canonique français est refusé. Un alias égal à la clé d'une autre fiche est refusé. Les synonymes français, comme « taux », restent possibles et l'homonymie demande toujours une précision. Les fiches IPCH ont déjà un titre français canonique et un titre anglais marqué comme traduction. Leur écran et leurs empreintes ne changent pas. Aucune n'est validée.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : traduction non marquée, second alias canonique, alias sur une autre clé. Séries relues : récupération, workflow, pilote : 26 passés.

Critères d'acceptation :

- KC-16 sur les trois refus : tenu
- Homonymie « taux » inchangée : tenu
- Écran IPCH inchangé, aucune validation : tenu

Pièges traités : faire passer une traduction pour le libellé canonique, ou faire pointer un alias vers une autre fiche

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
