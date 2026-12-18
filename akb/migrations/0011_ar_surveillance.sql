-- Module 2 étape 9 : contrainte de rétractation. Pas de données de joueurs.

alter table ar.documents add constraint ar_documents_retraction_status_check
  check (retraction_status in (
    'aucune_alerte','correction','retractation','retrait_de_version'));
