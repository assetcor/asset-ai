from pathlib import Path

from asset_ia.governance.store import LICENSE_CLASSES


def test_license_classes_match_module_2():
    assert LICENSE_CLASSES == frozenset(
        {"libre", "public_protege", "restreint", "interne"}
    )


def test_adr_0011_names_first_sources_without_hardcoded_quotas():
    text = Path("docs/decisions/ADR-0011-licences-sources-depart.md").read_text(
        encoding="utf-8"
    )
    for name in ("Crossref", "OpenAlex", "arXiv"):
        assert name in text
    assert "restreint" in text
    assert "terms_checked_on" in text
    for needle in ("req/s", "requests per", "120 requêtes"):
        assert needle not in text
