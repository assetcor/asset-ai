# Rapport — empreinte dans la citation

Étape : faire porter à une citation la même empreinte que la fiche et l'écran

Résumé : une citation de la méthode IPCH affiche l'empreinte de son paquet et le badge non validée. Elle n'est pas présentée comme un fait. Cette empreinte est celle de l'écran. Valider une autre fiche de test change son empreinte citée. Aucune fiche IPCH n'est validée. L'écran de revue n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/response/cite.py`, `tests/test_knowledge_deprecate.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la citation candidate contient son empreinte ; après validation l'empreinte citée change ; la méthode IPCH est citée non validée avec l'empreinte de l'écran. Séries relues : citation et pilote, 2 passés.

Critères d'acceptation :

- Empreinte citée identique à l'écran : tenu
- Badge non validée : tenu
- Aucune validation IPCH : tenu

Pièges traités : citer une fiche sans l'empreinte qui permet de la reconnaître

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
