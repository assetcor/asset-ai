"""Ingestion d'un snapshot Play vers l'AKB. Module 1, étape 3."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from asset_ia.akb.asset_play.entry import admit_report
from asset_ia.akb.asset_play.mapper import map_play_snapshot, reject_player_keys
from asset_ia.akb.asset_play.persist import persist_remote
from asset_ia.akb.asset_play.render import render_html, render_text
from asset_ia.akb.asset_play.store import AssetPlayArchive, FileArchive
from asset_ia.contracts import repo_root
from asset_ia.errors import INPUT_INVALID, AssetError


def ingest_play_payload(
    payload: dict,
    *,
    kind: str,
    sent_at: Optional[str] = None,
    render: Optional[dict] = None,
    archive: Optional[AssetPlayArchive] = None,
    remote: bool = False,
    source: str = "analytics_go",
    reference_report_id: Optional[str] = None,
) -> dict:
    reject_player_keys(payload)
    report = map_play_snapshot(
        payload,
        kind=kind,
        sent_at=sent_at,
        reference_report_id=reference_report_id,
    )
    html = {"format": "html", "content": render_html(report)}
    texte = {"format": "texte", "content": render_text(report)}
    store = archive or AssetPlayArchive()
    admit_report(report, html["content"], archive=store)
    admit_report(report, texte["content"], archive=store)
    extra = None if render is None else str(render.get("content") or "")
    if extra:
        admit_report(report, extra, archive=store)
    stored = store.deposit(report)
    store.store_render(stored["report_id"], html)
    store.store_render(stored["report_id"], texte)
    if remote:
        persist_remote(stored, html, source=source)
    return stored


def _load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "le snapshot doit être un objet JSON")
    return payload


def main(argv: Optional[list] = None) -> int:
    parser = argparse.ArgumentParser(description="Archiver un snapshot Asset Play dans l'AKB")
    parser.add_argument("--snapshot", required=True)
    parser.add_argument("--render")
    parser.add_argument("--kind", choices=("essai", "publie"), default="essai")
    parser.add_argument("--sent-at")
    parser.add_argument("--out-dir")
    parser.add_argument("--remote", action="store_true")
    parser.add_argument("--source", default="analytics_go")
    parser.add_argument("--reference")
    args = parser.parse_args(argv)
    payload = _load_json(Path(args.snapshot))
    render = None
    if args.render:
        render = {"format": "texte", "content": Path(args.render).read_text(encoding="utf-8")}
        suffix = Path(args.render).suffix.lower()
        if suffix in {".html", ".htm"}:
            render["format"] = "html"
        elif suffix == ".md":
            render["format"] = "texte"
    out_dir = Path(args.out_dir) if args.out_dir else repo_root() / "akb" / "archive"
    archive = FileArchive(out_dir)
    stored = ingest_play_payload(
        payload,
        kind=args.kind,
        sent_at=args.sent_at,
        render=render,
        archive=archive,
        remote=args.remote,
        source=args.source,
        reference_report_id=args.reference,
    )
    print(json.dumps({"report_id": stored["report_id"], "hash": stored["hash"], "kind": stored["kind"]}))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssetError as error:
        print(json.dumps(error.to_object()), file=sys.stderr)
        raise SystemExit(1)
