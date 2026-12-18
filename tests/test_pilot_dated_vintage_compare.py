import os
from pathlib import Path

import pytest

from asset_ia.product.hicp_sd import pilot_dated_vintage_diffs


@pytest.mark.skipif(
    not os.environ.get("ASSET_IA_CORPUS_ROOT"),
    reason="ASSET_IA_CORPUS_ROOT requis",
)
def test_same_vintage_corpus_has_no_diffs():
    root = Path(os.environ["ASSET_IA_CORPUS_ROOT"])
    rates = root / "sd/prc_hicp_minr__eurostat__2026-11-25.csv"
    ctr = root / "sd/prc_hicp_ctr__eurostat__2026-11-25.csv"
    if not rates.is_file() or not ctr.is_file():
        pytest.skip("CSV 2026-11-25 absents")
    diffs = pilot_dated_vintage_diffs(rates, ctr, rates, ctr)
    assert diffs == []