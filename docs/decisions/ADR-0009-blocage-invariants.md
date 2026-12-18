# ADR-0009 — Échec d'invariant du rapport

## Statut
Décidé le 16 novembre 2026, en suivant la recommandation du guide, pour débloquer S3.5.

## Contexte
Un rapport Asset Play peut échouer un invariant de somme (fenêtres, lots, niveaux) ou une concordance texte ↔ JSON. Deux options : bloquer l'envoi, ou envoyer avec un avertissement.

## Décision
Bloquer. Un invariant de somme échoué, un texte dont un chiffre contredit le JSON, ou une copie postérieure à l'envoi refusent l'admission. L'e-mail du dimanche ne part pas.

## Conséquences
- L'admission précède l'envoi.
- Les codes restent typés (`PRECONDITION_FAILED`).
- Un essai local (`analytics:go`) échoue aussi à l'archivage si l'admission échoue.
