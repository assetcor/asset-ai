from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_ecart_hint import ecart_code_hint_payload, suggest_e15_ecart_code

_OPEN = {
    "dated_fiche_import_ready": True,
    "review_decisions_pending": 6,
    "journal_line_count": 0,
    "stale_item_ids_count": 0,
    "human_actions_count": 6,
    "human_blockers_remaining": True,
    "publishable": False,
    "strict_preflight_ok": True,
}


def test_suggest_open_e15():
    text = suggest_e15_ecart_code(_OPEN, gate_clear=False, suite_note="971 pass / 5 skip")
    assert "vague1" in text
    assert "journal 0/6" in text
    assert "levée decision_humaine" in text
    assert "971 pass" in text


def test_ecart_payload_validates_contract():
    payload = ecart_code_hint_payload(_OPEN, gate_clear=False, suite_note="971 pass / 5 skip")
    validate("pilot_e15_ecart_code_hint.v1.json", payload)


def test_suggest_closed_e15():
    closed = {
        **_OPEN,
        "journal_line_count": 6,
        "review_decisions_pending": 0,
        "human_blockers_remaining": False,
    }
    text = suggest_e15_ecart_code(closed, gate_clear=True)
    assert "levée outillage E-15" in text
    assert "gate 0" in text
    assert "aucune fiche validated" in text