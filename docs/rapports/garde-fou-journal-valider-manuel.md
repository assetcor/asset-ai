# Rapport — garde-fou journal valider manuel + CLI checklist

Étape : rebuild refuse après ligne `valider` ; CLI refuse checklist invalide

Résumé : si une ligne `valider` est introduite dans le journal hors append contrôlé, le rebuild échoue explicitement (rejeu `valider` refusé ou garde-fou « aucune fiche validée »). Le script décision valide le fichier checklist contre le contrat avant rebuild. Specs README et rapport indicateurs 7.6 mis à jour (hints, parcours H–N).

Fichiers créés ou modifiés : `tests/test_pilot_journal_valider_guard.py`, `tests/test_scripts_pilot_cli.py`, `docs/rapports/indicateurs-pilote-7-6.md`, `docs/specs/README.md`, `docs/produit/corpus-manquant.md`.

Tests ajoutés : garde valider ; CLI checklist. Suite entière : 884 passés, 1 ignoré. Validées : aucune.

Points restants : six décisions légitimes ; `expires_on`