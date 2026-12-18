"""Rendus HTML et texte dérivés du JSON. Module 1, S3.6. Aucun chiffre inventé."""

from __future__ import annotations

from html import escape

from asset_ia.akb.asset_play.report import validate_report
from asset_ia.errors import INPUT_INVALID, AssetError

LEVEL_LABELS = {
    "etabli": "Établi",
    "indicatif": "Indicatif",
    "non_etabli": "Non établi",
}


def render_text(report: dict) -> str:
    validate_report(report)
    snap = report["snapshot"]
    lines = [
        f"Asset Play {report['report_id']} ({report['kind']})",
        "Portefeuille simulé. Ce n'est pas une performance réelle.",
        f"Copie {snap['snapshot_id']} {snap['taken_at']}",
        f"Période {snap.get('period_start', '')} → {snap.get('period_end', '')}",
        f"{snap['trades']} trades, {snap['subjects']} sujets qui ont tradé, "
        f"{snap.get('portfolios', '')} portefeuilles, "
        f"{snap.get('capital_bench_subjects', '')} sujets au banc de capital.",
        f"Hors copie : {snap['fees_excluded']} frais exclus, "
        f"{snap['after_cutoff_excluded']} trades postérieurs exclus.",
        "",
        "Parties",
    ]
    for part in report["parts"]:
        lines.append(f"{part['id']}. {part['title']}")
    lines.extend(["", "Résultats"])
    for item in report["results"]:
        level = LEVEL_LABELS.get(item["level"])
        if level is None:
            raise AssetError(INPUT_INVALID, f"niveau inconnu : {item['level']}")
        lines.append(f"- {item['key']} [{level}] n={item['n']} : {item['statement']}")
        payload = item.get("value")
        if isinstance(payload, dict):
            details = ", ".join(f"{key}={payload[key]}" for key in payload)
            lines.append(f"  Valeurs : {details}")
        lines.append(f"  Lecture permise : {item['allowed_reading']}")
        lines.append(f"  Lecture interdite : {item['forbidden_reading']}")
        if item.get("reason"):
            lines.append(f"  Cause : {item['reason']}")
    proto = report["protocol"]
    lines.extend(
        [
            "",
            "Protocole",
            f"Fenêtres {proto['windows_days']} jours, trades {proto.get('window_trades', [])}.",
            f"Seuil de publication {proto['publish_threshold_subjects']} sujets. "
            f"Quantile {proto['quantile']['method']} type {proto['quantile']['type']}.",
        ]
    )
    return "\n".join(lines) + "\n"


def render_html(report: dict) -> str:
    text_lines_as_source = render_text(report)
    snap = report["snapshot"]
    parts = "".join(
        f"<li>{escape(str(part['id']))}. {escape(str(part['title']))}</li>"
        for part in report["parts"]
    )
    rows = []
    for item in report["results"]:
        level = LEVEL_LABELS[item["level"]]
        reason = escape(str(item["reason"])) if item.get("reason") else ""
        payload = item.get("value") if isinstance(item.get("value"), dict) else {}
        values = escape(", ".join(f"{key}={payload[key]}" for key in payload))
        rows.append(
            "<tr>"
            f"<td>{escape(item['key'])}</td>"
            f"<td>{escape(level)}</td>"
            f"<td>{escape(str(item['n']))}</td>"
            f"<td>{escape(item['statement'])}"
            f"{'<br>' + values if values else ''}</td>"
            f"<td>{escape(item['allowed_reading'])}</td>"
            f"<td>{escape(item['forbidden_reading'])}</td>"
            f"<td>{reason}</td>"
            "</tr>"
        )
    proto = report["protocol"]
    return (
        "<!DOCTYPE html><html lang=\"fr\"><head><meta charset=\"utf-8\">"
        f"<title>{escape(report['report_id'])}</title></head><body>"
        "<p><strong>Portefeuille simulé.</strong> Ce n'est pas une performance réelle.</p>"
        f"<p>Rapport {escape(report['report_id'])} ({escape(report['kind'])}). "
        f"Copie {escape(snap['snapshot_id'])} {escape(snap['taken_at'])}. "
        f"{escape(str(snap['trades']))} trades, {escape(str(snap['subjects']))} sujets.</p>"
        f"<ol>{parts}</ol>"
        "<table border=\"1\" cellpadding=\"6\" cellspacing=\"0\">"
        "<tr><th>Résultat</th><th>Niveau</th><th>n</th><th>Énoncé</th>"
        "<th>Lecture permise</th><th>Lecture interdite</th><th>Cause</th></tr>"
        f"{''.join(rows)}</table>"
        f"<p>Protocole : fenêtres {escape(str(proto['windows_days']))}, "
        f"seuil {escape(str(proto['publish_threshold_subjects']))} sujets, "
        f"quantile {escape(proto['quantile']['method'])} type "
        f"{escape(str(proto['quantile']['type']))}.</p>"
        f"<pre>{escape(text_lines_as_source)}</pre>"
        "</body></html>\n"
    )
