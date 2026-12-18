# Rapport — validation sans empreinte refusée

Étape : refuser de poser validated sans l'empreinte du paquet

Résumé : une décision `valider` exige l'empreinte du paquet courant. Sans empreinte, la fiche reste en revue. Avec une autre empreinte, la décision est refusée. L'empreinte acceptée est conservée, comme pour le message. Les autres motifs de refus, checklist incomplète ou dépendance non résolue, restent examinés avant cette exigence. Les fiches IPCH ne sont pas validées. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, les tests qui validaient une fiche de fixture, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le cycle de l'élasticité refuse d'abord une validation sans empreinte, puis accepte l'empreinte affichée et la conserve sur la fiche lue. Suite entière : 652 passés.

Critères d'acceptation :

- Validation sans empreinte refusée : tenu
- Empreinte fausse refusée : tenu
- Aucune validation IPCH : tenu

Pièges traités : poser validated par un appel direct qui ne cite pas le paquet affiché

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
