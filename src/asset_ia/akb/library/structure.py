"""Structuration déterministe. Pas de modèle. Le texte d'un document est une donnée."""

from __future__ import annotations

import re
from typing import Iterable, List, Optional, Sequence, Tuple

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

# Spec 8.3 : « environ 500 jetons ». Pas de tokenizer de modèle : fenêtre de 500 mots, sans chevauchement (non chiffré).
WORD_WINDOW = 500
_REF_TITLES = frozenset({"references", "bibliography", "références", "bibliographie"})
_MD_HEADING = re.compile(r"^(#{1,6})\s+(.+)$")
_NUM_HEADING = re.compile(r"^(\d+\.(?:\d+\.)*)\s+(.+)$")


def structure_version(
    library: ResearchLibrary,
    version_id: str,
    *,
    actor: str,
    tables: Optional[Sequence[dict]] = None,
) -> List[dict]:
    if version_id not in library.versions:
        raise AssetError(INPUT_INVALID, "version inconnue")
    version = library.versions[version_id]
    if any(item["version_id"] == version_id for item in library.passages.values()):
        raise AssetError(PRECONDITION_FAILED, "version déjà structurée")
    if not version.get("text_stored") or not version.get("text"):
        raise AssetError(PRECONDITION_FAILED, "pas de texte natif à structurer")
    references: List[str] = []
    position = 0
    created: List[dict] = []
    for path, body in _sections(version["text"]):
        if _is_references(path):
            references.extend(line.strip() for line in body.splitlines() if line.strip())
            continue
        for chunk in _windows(body):
            position += 1
            created.append(
                library.add_passage(
                    version_id,
                    actor=actor,
                    text=chunk,
                    section_path=path,
                    position=position,
                )
            )
    version["references"] = references
    for index, table in enumerate(tables or (), start=1):
        library.add_table(version_id, actor=actor, table=table, position=index)
    return created


def _sections(text: str) -> Iterable[Tuple[str, str]]:
    current = "body"
    buf: List[str] = []
    for line in text.splitlines():
        heading = _heading(line)
        if heading is None:
            buf.append(line)
            continue
        body = "\n".join(buf).strip()
        if body:
            yield current, body
        current = heading
        buf = []
    body = "\n".join(buf).strip()
    if body:
        yield current, body


def _heading(line: str) -> Optional[str]:
    stripped = line.strip()
    if not stripped:
        return None
    markdown = _MD_HEADING.match(stripped)
    if markdown:
        return markdown.group(2).strip()
    numbered = _NUM_HEADING.match(stripped)
    if numbered and numbered.group(2)[:1].isupper():
        return stripped
    return None


def _is_references(path: str) -> bool:
    token = path.strip().rstrip(":").split()[-1].lstrip("#").lower()
    return token in _REF_TITLES


def _windows(body: str) -> Iterable[str]:
    words = body.split()
    if not words:
        return
    if len(words) <= WORD_WINDOW:
        yield " ".join(words)
        return
    for start in range(0, len(words), WORD_WINDOW):
        yield " ".join(words[start : start + WORD_WINDOW])
