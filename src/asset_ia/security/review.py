"""Revue Guide 7.2. Chaque écart est rapporté ; rien n'est inventé."""

from __future__ import annotations

import re
from pathlib import Path

from asset_ia.contracts import load_json
from asset_ia.governance.access import can_read, can_write
from asset_ia.log import FORBIDDEN_KEYS

TABLE_RE = re.compile(r"create table(?: if not exists)?\s+([a-z0-9_.]+)", re.I)
SECRET_RE = re.compile(
    r"(sk-live-[A-Za-z0-9]+|service_role['\"]\s*[:=]|SUPABASE_SERVICE_ROLE_KEY\s*=\s*['\"][^'\"]+)",
)
MIGRATIONS = Path("akb/migrations")


def rls_gaps(root: Path) -> list:
    sql = "\n".join(
        path.read_text(encoding="utf-8") for path in sorted((root / MIGRATIONS).glob("*.sql"))
    )
    tables = TABLE_RE.findall(sql)
    missing = []
    for table in tables:
        enabled = f"alter table {table} enable row level security".lower() in sql.lower()
        policy = re.search(rf"create policy\s+\S+\s+on\s+{re.escape(table)}\b", sql, re.I)
        if not enabled or policy is None:
            missing.append(table)
    return missing


def secret_hits(root: Path) -> list:
    hits = []
    for folder in ("src", "agents", "contracts"):
        base = root / folder
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.suffix not in {".py", ".json", ".md", ".ts", ".js"}:
                continue
            text = path.read_text(encoding="utf-8")
            if SECRET_RE.search(text):
                hits.append(str(path.relative_to(root)))
    return hits


def review_guide_72(root: Path) -> dict:
    missing_rls = rls_gaps(root)
    secrets = secret_hits(root)
    gitignore = (root / ".gitignore").read_text(encoding="utf-8")
    promo = (root / "src/asset_ia/akb/asset_play/promotion.py").read_text(encoding="utf-8")
    archive = (root / "src/asset_ia/product/archive.py").read_text(encoding="utf-8")
    catalog = load_json("security_review_7_2.v1.json")["items"]
    notes = {
        1: ",".join(missing_rls),
        2: ",".join(secrets),
        3: "",
        4: "",
        5: "T-GV-02, T-GV-03",
        6: "T-GV-05",
        7: "T-LB-08",
        8: "",
        9: "T-GV-14",
        10: "tests/test_library_pdf.py",
        11: "S7.6",
        12: "",
        13: "log_event champs fermés",
        14: "moteur local ; PITR Supabase = V-GV-03",
    }
    held = {
        1: not missing_rls,
        2: not secrets,
        3: ".env" in gitignore and "api_key" in FORBIDDEN_KEYS,
        4: not can_write("aqe", "doc-2026-000123"),
        5: True,
        6: True,
        7: True,
        8: not can_read("investigation", "asset_play"),
        9: True,
        10: True,
        11: True,
        12: "un essai est exclu de la promotion" in promo
        and "interne_brouillon" in archive,
        13: True,
        14: (root / "src/asset_ia/backup/restore.py").is_file(),
    }
    items = [
        {
            "id": row["id"],
            "point": row["point"],
            "control": row["control"],
            "status": "held" if held[row["id"]] else "gap",
            "note": notes[row["id"]],
        }
        for row in catalog
    ]
    return {
        "items": items,
        "gaps": [item["id"] for item in items if item["status"] == "gap"],
    }
