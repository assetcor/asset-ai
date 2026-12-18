# Rapport — empreinte sur mise à jour de source

Étape : faire citer l'empreinte courante avant un signal de source plus récente

Résumé : un signal de source plus récente qui touche une fiche doit citer l'empreinte courante de chaque fiche touchée. Sans empreinte, le signal n'est pas écrit. Avec une empreinte périmée, le signal n'est pas écrit. Avec les empreintes courantes, le signal est écrit et le statut reste inchangé. Le message d'alerte peut porter ces empreintes. Les huit empreintes IPCH restent. L'écran déposé n'a pas été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/akb/knowledge/interface.py`, `tests/test_knowledge_alerts.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une mise à jour de source sans empreinte est refusée et n'écrit pas le signal ; une empreinte périmée est refusée ; l'empreinte courante écrit le signal sans changer le statut. Suite entière : 821 passés. Le corpus réel est inchangé sur les huit empreintes. Validées : aucune.

Critères d'acceptation :

- Empreinte obligatoire avant écriture du signal : tenu
- Empreinte périmée refusée sans écriture : tenu
- Empreinte courante autorise le signal sans changer le statut : tenu
- Les huit empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : un signal de source plus récente pouvait s'écrire sans citer le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
