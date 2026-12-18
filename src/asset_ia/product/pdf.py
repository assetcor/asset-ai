"""PDF minimal pour les jeux de test. Pas un adaptateur HTTP."""


def render_pdf(text: str) -> bytes:
    escaped = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    stream = f"BT /F1 12 Tf 72 720 Td ({escaped}) Tj ET\n"
    stream_b = stream.encode("latin-1")
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
        "/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
        f"<< /Length {len(stream_b)} >>\nstream\n".encode("latin-1")
        + stream_b
        + b"endstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    chunks = [b"%PDF-1.4\n"]
    offsets = [0]
    for index, body in enumerate(objects, start=1):
        offsets.append(sum(len(part) for part in chunks))
        if isinstance(body, bytes):
            chunks.append(f"{index} 0 obj\n".encode("latin-1") + body + b"\nendobj\n")
        else:
            chunks.append(f"{index} 0 obj\n{body}\nendobj\n".encode("latin-1"))
    xref_at = sum(len(part) for part in chunks)
    xref = ["xref", f"0 {len(objects) + 1}", "0000000000 65535 f "]
    for offset in offsets[1:]:
        xref.append(f"{offset:010d} 00000 n ")
    trailer = (
        "\n".join(xref)
        + f"\ntrailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
        + f"startxref\n{xref_at}\n%%EOF\n"
    )
    chunks.append(trailer.encode("latin-1"))
    return b"".join(chunks)
