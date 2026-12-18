from asset_ia.akb.asset_play.entry import admit_report
from asset_ia.akb.asset_play.render import render_html, render_text
from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.akb.asset_play.store import FileArchive
from asset_ia.akb.asset_play.ingest import ingest_play_payload
import json
from pathlib import Path


def _snapshot() -> dict:
    return json.loads(Path("tests/fixtures/play_snapshot_aai_v3.json").read_text(encoding="utf-8"))


def test_html_and_text_reuse_json_figures_and_levels():
    report = load_aai_v3()
    html = render_html(report)
    text = render_text(report)
    assert "730" in html and "509" in html
    assert "730" in text and "509" in text
    assert "Établi" in html and "Indicatif" in html and "Non établi" in html
    assert "Établi" in text
    assert "simulé" in html.lower() or "simule" in html.lower()
    # AP-01 : comportement simulé nommé comme tel, pas comme réel.
    assert "<script" not in html.lower()
    for item in report["results"]:
        assert item["statement"] in html
        assert item["statement"] in text
        assert item["allowed_reading"] in text
        assert item["forbidden_reading"] in text
    assert len(report["parts"]) == 12
    for part in report["parts"]:
        assert part["title"] in html


def test_generated_render_passes_concordance():
    report = load_aai_v3()
    admit_report(report, render_html(report))
    admit_report(report, render_text(report))


def test_html_follows_json_when_a_count_changes():
    report = load_aai_v3()
    report["results"][0]["statement"] = "731 trades, achats 69,7 %, ventes 30,3 %"
    html = render_html(report)
    assert "731 trades" in html
    assert report["results"][0]["statement"] in html


def test_ingest_writes_generated_html_and_text(tmp_path):
    archive = FileArchive(tmp_path)
    stored = ingest_play_payload(_snapshot(), kind="essai", archive=archive)
    html = (tmp_path / f"{stored['report_id']}.html").read_text(encoding="utf-8")
    text = (tmp_path / f"{stored['report_id']}.texte").read_text(encoding="utf-8")
    assert "730" in html and "Établi" in html
    assert "730" in text and "509" in text
