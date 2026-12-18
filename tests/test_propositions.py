"""Propositions devenues ADR. Thème toujours incomplet."""

from asset_ia.product.gaps import load_theme
from asset_ia.contracts import repo_root


def test_signed_adrs_exist_and_theme_is_empty():
    folder = repo_root() / "docs" / "decisions"
    for number in ("0003", "0006", "0008", "0013", "0015"):
        assert any(path.name.startswith(f"ADR-{number}") for path in folder.glob("ADR-*.md"))
    theme = load_theme()
    assert theme["family"] == "B"
    assert theme["question"]
