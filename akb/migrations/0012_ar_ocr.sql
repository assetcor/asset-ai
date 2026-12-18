-- Module 2 étape 11 : chiffres OCR non vérifiés. Pas de données de joueurs.

alter table ar.document_versions add column numeric_verified boolean;
alter table ar.document_versions add column unverified_numerics jsonb not null default '[]'::jsonb;
