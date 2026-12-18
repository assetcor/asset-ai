"""Partie 6.3 — catalogue des messages du guide."""

import pytest

from asset_ia.contracts import load_json
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.messages import (
    assert_payload_catalog_aligned,
    build_message,
    guide_6_3_types,
    message_types,
    payload_schema,
)


WORD_TYPES = (
    "orchestrator.task.create",
    "orchestrator.task.status",
    "aqe.compute.request",
    "aqe.compute.result",
    "sourcedata.dataset.request",
    "sourcedata.dataset.result",
    "validation.check.request",
    "validation.check.result",
    "response.render.request",
    "response.render.result",
    "library.search.request",
    "library.search.result",
    "library.document.register",
    "library.study.register",
    "library.relation.propose",
    "library.validation.request",
    "library.validation.result",
    "library.retraction.alert",
    "knowledge.get",
    "knowledge.search",
    "knowledge.propose",
    "knowledge.review.assign",
    "knowledge.review.decision",
    "knowledge.contest",
    "knowledge.deprecate",
    "knowledge.revalidation.alert",
    "gov.object.register",
    "gov.relation.create",
    "gov.run.start",
    "gov.run.finish",
    "gov.event.log",
    "gov.manifest.create",
    "gov.access.check",
    "gov.external_call.guard",
    "gov.forecast.record",
    "gov.forecast.outcome",
    "gov.source.health",
    "gov.index.reindex",
)

EXTRAS = (
    "investigation.plan.create",
    "investigation.complete",
    "knowledge.get.result",
    "knowledge.search.result",
    "knowledge.metrics",
    "knowledge.metrics.result",
    "knowledge.surveillance.tick",
    "knowledge.surveillance.tick.result",
)


def test_guide_6_3_types_match_the_word_table():
    assert guide_6_3_types() == frozenset(WORD_TYPES)
    assert len(WORD_TYPES) == 38


def test_catalog_is_guide_plus_declared_extras():
    assert_payload_catalog_aligned()
    types = message_types()
    assert frozenset(WORD_TYPES) <= types
    assert types - frozenset(WORD_TYPES) == frozenset(EXTRAS)
    for kind in types:
        assert payload_schema(kind).endswith(".v1.json")


def test_unknown_catalog_type_is_refused():
    with pytest.raises(AssetError) as caught:
        build_message(
            message_type="agent.do_anything",
            message_id="msg-20261118-000001",
            task_id="task-0041",
            sent_at="2026-11-18T09:00:00Z",
            sender="orchestrator",
            payload={},
        )
    assert caught.value.code == INPUT_INVALID


def test_guide_inventory_file_lists_extras_with_reason():
    payload = load_json("message_guide_63.v1.json")
    extras = {item["type"]: item["why"] for item in payload["extras"]}
    assert set(extras) == set(EXTRAS)
    for why in extras.values():
        assert why
