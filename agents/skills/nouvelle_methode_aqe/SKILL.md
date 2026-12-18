---
name: skill.nouvelle_methode_aqe
description: Ajouter une méthode AQE : fiche, code, tests de référence, propriétés, différentiels, enveloppe.
---

# skill.nouvelle_methode_aqe

À utiliser seulement pour une méthode du catalogue.

1. Lire la fiche dans `docs/specs` (catalogue AQE, famille et sous-domaine). Si la fiche manque, s'arrêter.
2. Écrire les tests de référence avant le code. Au moins trois cas sourcés.
3. Le calcul est du code. Un modèle de langage ne produit aucun chiffre.
4. Chaque précondition bloquante a un code typé et une alternative.
5. La sortie est une enveloppe `result_envelope.v1`. Pas de flottant pour un montant.
6. Enregistrer la méthode dans le registre, avec version. Une formule changée est une nouvelle version.
7. Aucune constante réglementaire en dur : la lire par clé datée, ou s'arrêter.
