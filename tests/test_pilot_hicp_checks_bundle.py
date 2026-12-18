import json

import pytest

from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.product.pilot_hicp_checks_bundle import parse_pilot_hicp_checks_stdout


def test_parse_rejects_trailing_garbage():
    one = json.dumps({"screen_digests_aligned": True})
    with pytest.raises(AssetError) as error:
        parse_pilot_hicp_checks_stdout(one + "\n{}")
    assert error.value.code == PRECONDITION_FAILED


def test_parse_rejects_empty_stdout():
    with pytest.raises(AssetError) as error:
        parse_pilot_hicp_checks_stdout("")
    assert error.value.code == PRECONDITION_FAILED