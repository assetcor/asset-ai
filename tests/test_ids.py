from datetime import datetime, timezone

import pytest

from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.ids import module_of, new_object_id, require_id


def test_wrong_prefix_is_refused():
    with pytest.raises(AssetError) as caught:
        require_id("foo-20261116-abcd1234")
    assert caught.value.code == INPUT_INVALID


def test_loose_body_is_refused():
    with pytest.raises(AssetError) as caught:
        require_id("apc-hello")
    assert caught.value.code == INPUT_INVALID


def test_examples_from_the_module_pass():
    require_id("apc-20261021-1017")
    require_id("aps-20261021-1017-lots")
    require_id("apr-aai-20261021-v3")
    require_id("doc-2026-000123")
    require_id("int-2026-0007-v1")
    require_id("ck.demande.elasticite_prix")
    require_id("run-20261102-000412")
    require_id("man-20261102-0008")
    require_id("fc-20261029-btc24h-0001")
    require_id("skill.plan_recherche")
    require_id("msg-20261102-000931")
    require_id("task-0041")


def test_knowledge_key_needs_domain_and_subject():
    with pytest.raises(AssetError):
        require_id("ck.finance")


def test_generator_uses_utc_calendar_and_does_not_reuse():
    moment = datetime(2026, 11, 16, 23, 30, tzinfo=timezone.utc)
    first = new_object_id("run-", now=moment)
    second = new_object_id("run-", now=moment)
    assert first.startswith("run-20261116-")
    assert first != second
    document = new_object_id("doc-", now=moment)
    assert document.startswith("doc-2026-")
    require_id(document, "doc-")


def test_prefix_selects_the_module():
    assert module_of("apr-aai-20261021-v3") == "asset_play"
    assert module_of("doc-2026-000123") == "library"
    assert module_of("ck.demande.elasticite_prix") == "knowledge"
    assert module_of("task-0041") is None


def test_generator_rejects_unknown_prefix():
    with pytest.raises(AssetError) as caught:
        new_object_id("player-")
    assert caught.value.code == INPUT_INVALID


def test_naive_clock_is_refused():
    with pytest.raises(AssetError):
        new_object_id("run-", now=datetime(2026, 11, 16, 12, 0, 0))
