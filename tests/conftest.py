"""Fixtures transverses (pilote IPCH : empreintes déposées non polluées entre tests)."""

from __future__ import annotations

import pytest


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "use_product_dated_decision: ne pas neutraliser dated_parametre_ipch.json en produit",
    )


@pytest.fixture(autouse=True)
def _isolate_dated_parametre_import(monkeypatch, request):
    if request.node.get_closest_marker("use_product_dated_decision"):
        yield
        return
    node_path = str(getattr(request.node, "path", "") or getattr(request.node, "fspath", ""))
    if "e2e" in node_path.replace("\\", "/"):
        yield
        return

    def _absent(**_kwargs):
        return None

    monkeypatch.setattr(
        "asset_ia.product.hicp_pilot.load_dated_parametre_decision",
        _absent,
    )
    monkeypatch.setattr(
        "asset_ia.product.hicp_import.load_dated_parametre_decision",
        _absent,
    )
    yield


@pytest.fixture()
def pre_dated_corpus_only():
    from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

    if dated_fiche_parcours_ready():
        pytest.skip("corpus produit post-saisie fiche datée")


@pytest.fixture(autouse=True)
def _restore_pilot_screen_digests():
    import asset_ia.product.hicp_pilot as pilot

    saved = dict(pilot.SCREEN_DIGESTS)
    yield
    pilot.SCREEN_DIGESTS = saved