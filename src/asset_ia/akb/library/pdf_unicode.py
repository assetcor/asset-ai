"""Texte PDF dont la police porte une carte ToUnicode. Un code absent est un échec."""

from __future__ import annotations

import re
import zlib
from typing import Dict, List, Optional, Tuple

from asset_ia.errors import INPUT_INVALID, AssetError

_OBJ = re.compile(rb"(\d+)\s+0\s+obj\b")
_PAGE = re.compile(rb"/Type\s*/Page(?!s)")
_SHOW = re.compile(
    br"/([A-Za-z0-9_.]+)\s+[0-9.]+\s+Tf"
    br"|<([0-9A-Fa-f]+)>\s*Tj"
    br"|\(((?:\\.|[^\\)])*)\)\s*Tj"
    br"|\]\s*TJ"
    br"|(?:^|(?<=[\s]))([qQ])(?=[\s]|$)"
)
_ESCAPES = {"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f", "(": "(", ")": ")", "\\": "\\"}


def mapped_text(pdf_bytes: bytes) -> Optional[str]:
    objects = _objects(pdf_bytes)
    if not any(b"begincmap" in body for body in objects.values()):
        return None
    fonts = _fonts(objects)
    pieces: List[str] = []
    for page in _pages(objects):
        pieces.append(_page_text(page, objects, fonts))
    text = "".join(pieces).strip()
    if not text:
        raise AssetError(INPUT_INVALID, "PDF à carte Unicode sans texte")
    return text


def _page_text(page: bytes, objects: Dict[int, bytes], fonts: dict) -> str:
    resources = page
    resource_ref = re.search(rb"/Resources\s+(\d+)\s+0\s+R", page)
    if resource_ref:
        resources = objects.get(int(resource_ref.group(1)), page)
    font_dict = re.search(rb"/Font\s*<<(.*?)>>", resources, re.DOTALL)
    local = {}
    if font_dict:
        for name, ref in re.findall(rb"/([A-Za-z0-9_.]+)\s+(\d+)\s+0\s+R", font_dict.group(1)):
            if int(ref) in fonts:
                local[name.decode()] = fonts[int(ref)]
    contents = [int(n) for n in re.findall(rb"/Contents\s+(\d+)\s+0\s+R", page)]
    array = re.search(rb"/Contents\s*\[(.*?)\]", page, re.DOTALL)
    if array:
        contents = [int(n) for n in re.findall(rb"(\d+)\s+0\s+R", array.group(1))]
    current = None
    stack: List[object] = []
    pieces: List[str] = []
    for content_id in contents:
        stream = objects.get(content_id, b"")
        for token in _SHOW.finditer(stream):
            if token.group(4):
                if token.group(4) == b"q":
                    stack.append(current)
                elif stack:
                    current = stack.pop()
                continue
            if token.group(1):
                current = local.get(token.group(1).decode())
                continue
            if token.group(3) is not None:
                pieces.append(_literal(token.group(3), current))
                continue
            if token.group(2) is not None:
                pieces.append(_hex(token.group(2), current))
                continue
            array = _text_array(stream, token.start())
            if array is None:
                continue
            for piece in re.finditer(br"<([0-9A-Fa-f]+)>|\(((?:\\.|[^\\)])*)\)", array):
                if piece.group(1) is not None:
                    pieces.append(_hex(piece.group(1), current))
                else:
                    pieces.append(_literal(piece.group(2), current))
    return "".join(pieces)


def _hex(blob: bytes, font: Optional[tuple]) -> str:
    if font is None:
        raise AssetError(INPUT_INVALID, "texte PDF sans police")
    if font[0] == "simple":
        return bytes.fromhex(blob.decode()).decode("latin-1")
    if font[0] != "map":
        raise AssetError(INPUT_INVALID, "police Identity sans carte Unicode")
    mapping, width = font[1], font[2]
    raw = bytes.fromhex(blob.decode())
    if len(raw) % width:
        raise AssetError(INPUT_INVALID, "code PDF de longueur impaire")
    pieces = []
    for index in range(0, len(raw), width):
        code = int.from_bytes(raw[index : index + width], "big")
        if code not in mapping:
            raise AssetError(INPUT_INVALID, "code PDF sans correspondance Unicode")
        pieces.append(mapping[code])
    return "".join(pieces)


def _text_array(stream: bytes, close: int) -> Optional[bytes]:
    depth = 0
    index = close
    while index >= 0:
        mark = stream[index : index + 1]
        if mark == b"]":
            depth += 1
        elif mark == b"[":
            depth -= 1
            if depth == 0:
                inside = stream[index + 1 : close]
                if b"<<" in inside or b" Tf" in inside:
                    return None
                return inside
        index -= 1
    return None


def _literal(raw: bytes, font: Optional[tuple]) -> str:
    text = _unescape(raw.decode("latin-1"))
    if font is None or font[0] == "simple":
        return text
    if font[0] != "map":
        raise AssetError(INPUT_INVALID, "police Identity sans carte Unicode")
    mapping, width = font[1], font[2]
    encoded = text.encode("latin-1")
    if len(encoded) % width:
        raise AssetError(INPUT_INVALID, "code PDF de longueur impaire")
    pieces = []
    for index in range(0, len(encoded), width):
        code = int.from_bytes(encoded[index : index + width], "big")
        if code not in mapping:
            raise AssetError(INPUT_INVALID, "code PDF sans correspondance Unicode")
        pieces.append(mapping[code])
    return "".join(pieces)


def _unescape(text: str) -> str:
    out = []
    index = 0
    while index < len(text):
        if text[index] == "\\" and index + 1 < len(text):
            nxt = text[index + 1]
            if nxt in _ESCAPES:
                out.append(_ESCAPES[nxt])
                index += 2
                continue
            if nxt in "01234567":
                digits = nxt
                index += 2
                while len(digits) < 3 and index < len(text) and text[index] in "01234567":
                    digits += text[index]
                    index += 1
                out.append(chr(int(digits, 8)))
                continue
            index += 2
            continue
        out.append(text[index])
        index += 1
    return "".join(out)


def _fonts(objects: Dict[int, bytes]) -> dict:
    maps = {oid: _cmap(body) for oid, body in objects.items() if b"begincmap" in body}
    fonts = {}
    for oid, body in objects.items():
        if b"/Font" not in body:
            continue
        type0 = b"/Subtype/Type0" in body or b"/Subtype /Type0" in body
        found = re.search(rb"/ToUnicode\s+(\d+)\s+0\s+R", body)
        if type0 and found and int(found.group(1)) in maps:
            mapping, width = maps[int(found.group(1))]
            fonts[oid] = ("map", mapping, width)
        elif type0:
            fonts[oid] = ("identity",)
        elif b"/Type" in body:
            fonts[oid] = ("simple",)
    return fonts


def _cmap(body: bytes) -> Tuple[dict, int]:
    mapping = {}
    space = re.search(rb"begincodespacerange\s*<([0-9A-Fa-f]+)>", body)
    width = max(1, len(space.group(1)) // 2) if space else 2
    for block in re.findall(rb"beginbfchar(.*?)endbfchar", body, re.DOTALL):
        for src, dst in re.findall(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block):
            mapping[int(src, 16)] = _utf16(dst)
    for block in re.findall(rb"beginbfrange(.*?)endbfrange", body, re.DOTALL):
        remainder = block
        for found in re.finditer(
            rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]", block, re.DOTALL
        ):
            dests = re.findall(rb"<([0-9A-Fa-f]+)>", found.group(3))
            start = int(found.group(1), 16)
            for offset, dst in enumerate(dests):
                mapping[start + offset] = _utf16(dst)
            remainder = remainder.replace(found.group(0), b"")
        for src, end, dst in re.findall(
            rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", remainder
        ):
            chars = [ord(char) for char in _utf16(dst)]
            for offset, code in enumerate(range(int(src, 16), int(end, 16) + 1)):
                copied = chars[:]
                copied[-1] += offset
                mapping[code] = "".join(chr(item) for item in copied)
    return mapping, width


def _utf16(hextext: bytes) -> str:
    raw = bytes.fromhex(hextext.decode())
    if len(raw) % 2:
        raw = b"\x00" + raw
    return raw.decode("utf-16-be")


def _pages(objects: Dict[int, bytes]) -> List[bytes]:
    for body in objects.values():
        if not re.search(rb"/Type\s*/Catalog", body):
            continue
        found = re.search(rb"/Pages\s+(\d+)\s+0\s+R", body)
        if found:
            pages: List[bytes] = []
            _walk(int(found.group(1)), objects, set(), pages)
            return pages
    return [body for body in objects.values() if _PAGE.search(body)]


def _walk(oid: int, objects: Dict[int, bytes], seen: set, pages: List[bytes]) -> None:
    if oid in seen:
        return
    seen.add(oid)
    body = objects.get(oid, b"")
    if _PAGE.search(body):
        pages.append(body)
        return
    for block in re.findall(rb"/Kids\s*\[(.*?)\]", body, re.DOTALL):
        for ref in re.findall(rb"(\d+)\s+0\s+R", block):
            _walk(int(ref), objects, seen, pages)


def _objects(pdf_bytes: bytes) -> Dict[int, bytes]:
    objects: Dict[int, bytes] = {}
    headers: Dict[int, bytes] = {}
    data = bytes(pdf_bytes)
    for match in _OBJ.finditer(data):
        oid = int(match.group(1))
        start = match.end()
        while data[start : start + 1] in (b"\r", b"\n", b" "):
            start += 1
        if data[start : start + 2] != b"<<":
            continue
        depth = 0
        index = start
        while index < len(data):
            if data[index : index + 2] == b"<<":
                depth += 1
                index += 2
                continue
            if data[index : index + 2] == b">>":
                depth -= 1
                index += 2
                if depth == 0:
                    break
                continue
            index += 1
        header = data[start:index]
        headers[oid] = header
        if data[index:].lstrip()[:6] == b"stream":
            length_match = re.search(rb"/Length\s+(\d+)", header)
            if length_match is None:
                objects[oid] = header
                continue
            length = int(length_match.group(1))
            cursor = data.find(b"stream", index) + len(b"stream")
            if data[cursor : cursor + 2] == b"\r\n":
                cursor += 2
            elif data[cursor : cursor + 1] == b"\n":
                cursor += 1
            payload = data[cursor : cursor + length]
            if b"FlateDecode" in header:
                try:
                    payload = zlib.decompress(payload)
                except zlib.error as exc:
                    raise AssetError(INPUT_INVALID, "flux PDF FlateDecode illisible") from exc
            objects[oid] = payload
        else:
            objects[oid] = header
    for oid, header in list(headers.items()):
        if b"/ObjStm" not in header:
            continue
        body = objects[oid]
        count = int(re.search(rb"/N\s+(\d+)", header).group(1))
        first = int(re.search(rb"/First\s+(\d+)", header).group(1))
        numbers = body[:first].decode("ascii").split()
        if len(numbers) != count * 2:
            raise AssetError(INPUT_INVALID, "flux d'objets PDF illisible")
        entries = [(int(numbers[i]), int(numbers[i + 1])) for i in range(0, len(numbers), 2)]
        for position, (inner, offset) in enumerate(entries):
            begin = first + offset
            end = first + entries[position + 1][1] if position + 1 < len(entries) else len(body)
            objects[inner] = body[begin:end]
    return objects
