from datetime import datetime, timezone

import pytest

from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.governance import Governance
from asset_ia.product.hicp_glossary import register_glossary

_PAGE = """
<html lang="en">
<meta property="article:published_time"  content="2026-03-09">
<meta name="explainerDate" content="1 January 1970">
<meta property="og:title" content="ECB glossary">
<meta name="author" content="European Central Bank">
<link rel="canonical" href="https://www.ecb.europa.eu/services/glossary/html/act4h.en.html">
"""


def test_the_glossary_is_registered_without_its_text(tmp_path):
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance, files_root=tmp_path)
    stored = register_glossary(library, _PAGE)
    assert stored["published_on"] == "2026-03-09"
    assert stored["title"] == "ECB glossary"
    assert stored["language"] == "en"
    assert stored["license_class"] == "public_protege"
    assert stored["text_stored"] is False
    assert stored["external_ids"]["url"].endswith("/act4h.en.html")
    assert stored["verification_status"] == "importe_non_verifie"


def test_the_epoch_placeholder_is_not_a_publication_date(tmp_path):
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance, files_root=tmp_path)
    with pytest.raises(AssetError) as error:
        register_glossary(library, '<meta name="explainerDate" content="1 January 1970">')
    assert error.value.code == INSUFFICIENT_DATA
