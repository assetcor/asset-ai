from decimal import Decimal

import pytest

from asset_ia.akb.library.extract import extract_native_pdf
from asset_ia.errors import INPUT_INVALID, AssetError


def _pdf(show: str) -> bytes:
    cmap = (
        "begincmap\n1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n"
        "1 beginbfchar\n<0048> <0048>\nendbfchar\nendcmap\n"
    ).encode("latin-1")
    stream = f"BT [10 20] /F1 12 Tf {show} ET\n".encode("latin-1")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (
            b"<< /Type /Page /Parent 2 0 R /Contents 4 0 R "
            b"/Resources << /Font << /F1 5 0 R >> >> >>"
        ),
        b"<< /Length " + str(len(stream)).encode("latin-1") + b" >>\nstream\n" + stream + b"endstream",
        b"<< /Type /Font /Subtype /Type0 /Encoding /Identity-H /ToUnicode 6 0 R >>",
        b"<< /Length " + str(len(cmap)).encode("latin-1") + b" >>\nstream\n" + cmap + b"endstream",
    ]
    chunks = [b"%PDF-1.4\n"]
    for index, body in enumerate(objects, start=1):
        chunks.append(f"{index} 0 obj\n".encode("latin-1") + body + b"\nendobj\n")
    chunks.append(b"trailer\n<< /Root 1 0 R >>\n%%EOF\n")
    return b"".join(chunks)


def test_a_unicode_map_decodes_the_character_it_names():
    result = extract_native_pdf(_pdf("<0048> Tj"))
    assert result["text"] == "H"
    assert result["extraction_method"] == "texte_natif"
    assert result["extraction_confidence"] == Decimal("1")


def test_an_octal_literal_uses_the_same_map():
    result = extract_native_pdf(_pdf(r"(\000H) Tj"))
    assert result["text"] == "H"


def test_a_code_absent_from_the_map_is_refused():
    with pytest.raises(AssetError) as error:
        extract_native_pdf(_pdf("<0049> Tj"))
    assert error.value.code == INPUT_INVALID
