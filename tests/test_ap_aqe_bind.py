from asset_ia.akb.asset_play.aqe_bind import bind_report, bindings_for
from asset_ia.akb.asset_play.report import KEYS, load_aai_v3
from asset_ia.aqe.registry import default_registry
from asset_ia.errors import PRECONDITION_FAILED, AssetError


def test_every_result_is_listed():
    bound = bind_report(load_aai_v3())
    assert [item["key"] for item in bound] == list(KEYS)


def test_attached_method_ids_exist_in_the_registry():
    registry = default_registry()
    for item in bind_report(load_aai_v3()):
        if item["method_id"] is None:
            assert item["gap"]
            continue
        spec = registry.get(item["method_id"])
        assert spec.method_version == item["method_version"]
        assert spec.family == item["family"]


def test_trades_par_sujet_uses_f10_quantile_type_7():
    item = bindings_for("trades_par_sujet")
    assert item["method_id"] == "f10.describe.quantile"
    report = load_aai_v3()
    bound = [row for row in bind_report(report) if row["key"] == "trades_par_sujet"][0]
    assert bound["parameters"]["quantile_type"] == 7
    assert bound["parameters"]["quantile_method"] == "percentile_cont"


def test_collective_median_uses_f10_n_min_precondition():
    item = bindings_for("medianes_collectives")
    assert item["method_id"] == "f10.precondition.run"
    assert item["precondition_id"] == "f10.n_min"


def test_duration_binds_to_catalogued_f4_13():
    item = bindings_for("duree")
    assert item["method_id"] == "f4.behavior.investors"
    assert "F4.13" in item["gap"]


def test_lots_gap_is_f6_10():
    item = bindings_for("lots")
    assert item["method_id"] is None
    assert "F6.10" in item["gap"]


def test_unknown_method_id_is_refused():
    from asset_ia.aqe.methods.identity import spec
    from asset_ia.aqe.registry import MethodRegistry

    registry = MethodRegistry()
    registry.register(spec)
    try:
        bind_report(load_aai_v3(), registry=registry)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("method_id hors registre accepté")
