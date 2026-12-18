import pytest

from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.ids import new_object_id
from asset_ia.log import log_event


def test_event_keeps_references_only():
    task_id = new_object_id("task-")
    run_id = new_object_id("run-")
    doc_id = new_object_id("doc-")
    event = log_event(
        task_id=task_id,
        run_id=run_id,
        component="gateway",
        level="info",
        message="appel refusé",
        refs=[doc_id],
    )
    assert event["timestamp"].endswith("Z")
    assert event["refs"] == [doc_id]
    assert "secret" not in event


def test_secret_field_is_refused():
    with pytest.raises(AssetError) as caught:
        log_event(
            task_id="task-0041",
            component="gateway",
            level="info",
            message="trace",
            api_key="valeur-qui-ne-doit-pas-passer",
        )
    assert caught.value.code == INPUT_INVALID
