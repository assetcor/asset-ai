"""Extraction PDF. Texte natif d'abord ; OCR seulement si aucun opérateur de texte."""

from __future__ import annotations

import re
import zlib
from decimal import Decimal
from typing import Dict, List

from asset_ia.akb.library.pdf_unicode import mapped_text
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, AssetError

EXTRACTION_METHODS = frozenset({"api_metadata", "texte_natif", "ocr", "manuel"})
# Limite reprise de LB-29 (plan de fichiers), pas un quota d'API.
MAX_PDF_BYTES = 50 * 1024 * 1024
_STREAM = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.DOTALL)
_FILTER = re.compile(rb"/Filter\s*/(\w+)")
_TEXT_OBJECT = re.compile(rb"(?:^|[\s])BT(?:$|[\s])")


def has_native_text(pdf_bytes: bytes) -> bool:
    _require_pdf(pdf_bytes)
    chunks = _content_streams(bytes(pdf_bytes))
    return any(_TEXT_OBJECT.search(chunk) for chunk in chunks)


def extract_native_pdf(pdf_bytes: bytes) -> Dict[str, object]:
    _require_pdf(pdf_bytes)
    decoded = mapped_text(bytes(pdf_bytes))
    if decoded is not None:
        return {
            "text": decoded,
            "extraction_method": "texte_natif",
            "extraction_confidence": Decimal("1"),
        }
    chunks = _content_streams(bytes(pdf_bytes))
    if not any(_TEXT_OBJECT.search(chunk) for chunk in chunks):
        raise AssetError(
            INSUFFICIENT_DATA,
            "PDF sans texte natif ; passer par l'OCR conditionnel",
        )
    pieces: List[str] = []
    for chunk in chunks:
        if not _TEXT_OBJECT.search(chunk):
            continue
        pieces.extend(_strings_from_stream(chunk.decode("latin-1")))
    text = " ".join(part for part in pieces if part)
    if not text:
        raise AssetError(INPUT_INVALID, "PDF natif sans chaîne extractible")
    return {
        "text": text,
        "extraction_method": "texte_natif",
        "extraction_confidence": Decimal("1"),
    }


def _content_streams(pdf_bytes: bytes) -> List[bytes]:
    streams = []
    for match in _STREAM.finditer(pdf_bytes):
        payload = match.group(1)
        header_start = pdf_bytes.rfind(b"obj", 0, match.start())
        header = pdf_bytes[header_start:match.start()] if header_start != -1 else b""
        filter_name = _FILTER.search(header)
        if filter_name:
            name = filter_name.group(1)
            if name == b"FlateDecode":
                try:
                    payload = zlib.decompress(payload)
                except zlib.error as exc:
                    raise AssetError(INPUT_INVALID, "flux PDF FlateDecode illisible") from exc
            else:
                continue
        streams.append(payload)
    return streams


def _strings_from_stream(stream: str) -> List[str]:
    found: List[str] = []
    i = 0
    length = len(stream)
    while i < length:
        if stream[i] == "(":
            literal, i = _read_literal(stream, i + 1)
            rest = stream[i : i + 8]
            if "Tj" in rest or "'" in rest or '"' in rest or "TJ" in rest:
                found.append(literal)
            continue
        i += 1
    return found


def _read_literal(stream: str, start: int):
    out = []
    i = start
    depth = 1
    while i < len(stream):
        char = stream[i]
        if char == "\\" and i + 1 < len(stream):
            nxt = stream[i + 1]
            mapping = {"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f", "(": "(", ")": ")", "\\": "\\"}
            if nxt in mapping:
                out.append(mapping[nxt])
                i += 2
                continue
            i += 2
            continue
        if char == "(":
            depth += 1
            out.append(char)
        elif char == ")":
            depth -= 1
            if depth == 0:
                return "".join(out), i + 1
            out.append(char)
        else:
            out.append(char)
        i += 1
    raise AssetError(INPUT_INVALID, "chaîne PDF non terminée")


def _require_pdf(pdf_bytes: bytes) -> None:
    if not isinstance(pdf_bytes, (bytes, bytearray)) or not pdf_bytes:
        raise AssetError(INPUT_INVALID, "PDF vide")
    if len(pdf_bytes) > MAX_PDF_BYTES:
        raise AssetError(INPUT_INVALID, "PDF trop volumineux")
    if not pdf_bytes.startswith(b"%PDF-"):
        raise AssetError(INPUT_INVALID, "fichier n'est pas un PDF")
