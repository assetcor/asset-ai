"""Module 2 — Research Library. Métadonnées d'abord ; pas de texte restreint."""

from asset_ia.akb.library.catalog import (
    COMPANY_PRESS_SOURCES,
    FIRST_SOURCES,
    INSTITUTIONAL_SOURCES,
    register_company_press_sources,
    register_first_sources,
    register_institutional_sources,
)
from asset_ia.akb.library.gold import corpus
from asset_ia.akb.library.extract import has_native_text
from asset_ia.akb.library.ingest import (
    RecordedClient,
    RecordedOcr,
    ingest_metadata,
    ingest_native_pdf,
    ingest_pdf,
)
from asset_ia.akb.library.metrics import citation_accuracy, coverage, duplicate_rate, recall_at_k
from asset_ia.akb.library.interface import dispatch
from asset_ia.akb.library.search import search
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import structure_version
from asset_ia.akb.library.relations import (
    display_divergence,
    propose_relation,
    set_divergence_status,
    validate_relation,
)
from asset_ia.akb.library.studies import create_study, set_study_status
from asset_ia.akb.library.surveillance import apply_retraction_alert, report_source_health

__all__ = [
    "COMPANY_PRESS_SOURCES",
    "FIRST_SOURCES",
    "INSTITUTIONAL_SOURCES",
    "RecordedClient",
    "RecordedOcr",
    "ResearchLibrary",
    "apply_retraction_alert",
    "citation_accuracy",
    "corpus",
    "coverage",
    "create_study",
    "dispatch",
    "duplicate_rate",
    "display_divergence",
    "propose_relation",
    "has_native_text",
    "ingest_metadata",
    "ingest_native_pdf",
    "ingest_pdf",
    "recall_at_k",
    "register_company_press_sources",
    "register_first_sources",
    "register_institutional_sources",
    "report_source_health",
    "search",
    "set_divergence_status",
    "set_study_status",
    "validate_relation",
    "structure_version",
]
