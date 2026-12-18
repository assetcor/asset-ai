"""Construit le JSON AAI à partir du snapshot Play. Aucun chiffre inventé."""

from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_EVEN
from typing import Any, Mapping

from asset_ia.akb.asset_play.report import KEYS
from asset_ia.clock import PARIS
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

PLAYER_KEYS = frozenset(
    {
        "subject_id",
        "profile_id",
        "email",
        "subject_map",
        "user_id",
        "full_name",
        "phone",
        "auth_id",
    }
)

PARTS = (
    (1, "Decisions"),
    (2, "Temps entre deux decisions"),
    (3, "Population"),
    (4, "Lots"),
    (5, "Apres un lot clos"),
    (6, "Durees"),
    (7, "Dernier instantane"),
    (8, "Cours et Bitcoin"),
    (9, "Groupes"),
    (10, "Du 20 au 21 octobre"),
    (11, "Niveau de chaque resultat"),
    (12, "Dehors"),
)

COPY_READ = "decrit cette copie"
THRESHOLD = 30
BTC_WEEKS_MIN = 8
BENCH_DAYS = 28


def reject_player_keys(payload: object, path: str = "payload") -> None:
    if isinstance(payload, Mapping):
        leaked = PLAYER_KEYS.intersection(payload)
        if leaked:
            raise AssetError(
                INPUT_INVALID,
                f"données de joueurs refusées : {path}.{sorted(leaked)[0]}",
            )
        for key, value in payload.items():
            reject_player_keys(value, f"{path}.{key}")
    elif isinstance(payload, list):
        for index, value in enumerate(payload):
            reject_player_keys(value, f"{path}[{index}]")


def _need(payload: Mapping[str, Any], path: str) -> Any:
    current: Any = payload
    for part in path.split("."):
        if not isinstance(current, Mapping) or part not in current or current[part] is None:
            raise AssetError(PRECONDITION_FAILED, f"champ manquant pour l'archivage : {path}")
        current = current[part]
    return current


def as_int(value: object, label: str) -> int:
    if isinstance(value, bool) or value is None:
        raise AssetError(INPUT_INVALID, f"{label} n'est pas un entier")
    if isinstance(value, int):
        return value
    if isinstance(value, Decimal):
        if value != value.to_integral_value():
            raise AssetError(INPUT_INVALID, f"{label} n'est pas un entier")
        return int(value)
    text = str(value)
    parsed = Decimal(text)
    if parsed != parsed.to_integral_value():
        raise AssetError(INPUT_INVALID, f"{label} n'est pas un entier")
    return int(parsed)


def as_decimal_text(value: object) -> str:
    return format(Decimal(str(value)), "f")


def _parse_utc(value: object) -> datetime:
    text = str(value).strip()
    if text.endswith("Z"):
        text = text[:-1]
    elif text.endswith("+00:00") or text.endswith("-00:00"):
        text = text[:-6]
    if "." in text:
        head, frac = text.split(".", 1)
        text = f"{head}.{(frac + '000000')[:6]}"
    try:
        moment = datetime.fromisoformat(text)
    except ValueError as error:
        raise AssetError(INPUT_INVALID, "horodatage de copie illisible") from error
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def _hours_to_seconds(value: object) -> int:
    seconds = Decimal(str(value)) * Decimal(3600)
    return int(seconds.to_integral_value(rounding=ROUND_HALF_EVEN))


def _pair(windows: list, earlier: str, later: str) -> dict:
    for item in windows:
        if item.get("earlier_code") == earlier and item.get("later_code") == later:
            return item
    raise AssetError(PRECONDITION_FAILED, f"paire de fenêtres absente : {earlier}-{later}")


def _result(
    key: str,
    level: str,
    unit: str,
    n: int,
    statement: str,
    allowed: str,
    forbidden: str,
    value: dict = None,
    reason: str = None,
) -> dict:
    item = {
        "key": key,
        "level": level,
        "unit": unit,
        "n": n,
        "statement": statement,
        "allowed_reading": allowed,
        "forbidden_reading": forbidden,
    }
    if value is not None:
        item["value"] = value
    if reason is not None:
        item["reason"] = reason
    return item


def map_play_snapshot(
    payload: dict,
    *,
    kind: str,
    sent_at: str = None,
    reference_report_id: str = None,
) -> dict:
    reject_player_keys(payload)
    if kind not in ("essai", "publie"):
        raise AssetError(INPUT_INVALID, "kind doit être essai ou publie")
    if kind == "publie" and not sent_at:
        raise AssetError(PRECONDITION_FAILED, "un rapport publié exige sent_at")
    if _need(payload, "schema_version") != "report-snapshot-v3":
        raise AssetError(PRECONDITION_FAILED, "snapshot Play : schema_version attendu report-snapshot-v3")

    figures = _need(payload, "figures")
    narrative = _need(payload, "narrative")
    counts = _need(payload, "archive_counts")
    bench = _need(payload, "validation_bench")
    windows = _need(narrative, "cohort_windows_table")
    pairs = _need(narrative, "cohort_pairs_table")
    lots_summary = _need(narrative, "lots_summary")
    groups = _need(narrative, "groups_summary")
    cash = _need(narrative, "cash_share_quartiles")
    btc = _need(narrative, "btc_detail")
    gap = _need(payload, "disposition_gap")
    trips = _need(payload, "round_trips")
    proof = _need(payload, "proof_v3")

    trades = as_int(_need(figures, "market_trades"), "figures.market_trades")
    subjects = as_int(_need(figures, "subject_count"), "figures.subject_count")
    buys = as_int(_need(figures, "buy_count"), "figures.buy_count")
    sells = as_int(_need(figures, "sell_count"), "figures.sell_count")
    trades_max = as_int(_need(figures, "trades_max"), "figures.trades_max")
    trades_median = as_int(_need(figures, "trades_median"), "figures.trades_median")
    trades_mean = as_int(_need(figures, "trades_mean"), "figures.trades_mean")
    fees = as_int(_need(counts, "fee_trades"), "archive_counts.fee_trades")
    after_cutoff = as_int(_need(counts, "after_cutoff_excluded"), "archive_counts.after_cutoff_excluded")
    prior_buys = as_int(_need(counts, "prior_buys"), "archive_counts.prior_buys")
    prior_sells = as_int(_need(counts, "prior_sells"), "archive_counts.prior_sells")
    prior = as_int(_need(figures, "reactions_prior"), "figures.reactions_prior")
    within_24h = as_int(_need(figures, "reactions_24h"), "figures.reactions_24h")
    portfolios = as_int(_need(cash, "portfolio_count"), "cash.portfolio_count")
    all_cash = as_int(_need(figures, "cash_all_cash"), "figures.cash_all_cash")
    zero_cash = as_int(_need(figures, "cash_zero"), "figures.cash_zero")
    mixed = portfolios - all_cash - zero_cash
    if mixed < 0:
        raise AssetError(PRECONDITION_FAILED, "I11 : cash all+mixed+zero incohérent")
    bench_subjects = as_int(_need(bench, "subject_count"), "validation_bench.subject_count")
    holdout_start = str(_need(bench, "holdout_start"))[:10]
    holdout_end = str(_need(bench, "holdout_end"))[:10]
    complete = as_int(_need(lots_summary, "complete_pairs"), "lots.complete_pairs")
    excluded = as_int(_need(lots_summary, "incomplete_pairs"), "lots.incomplete_pairs")
    closed = as_int(_need(figures, "lot_closed_slices"), "figures.lot_closed_slices")
    open_slices = as_int(_need(figures, "lot_open_slices"), "figures.lot_open_slices")
    with_closed = as_int(_need(lots_summary, "with_closed_lot"), "lots.with_closed_lot")
    without_closed = as_int(_need(lots_summary, "without_closed_lot"), "lots.without_closed_lot")
    followed = as_int(_need(figures, "after_followed"), "figures.after_followed")
    eligible = as_int(_need(figures, "after_eligible"), "figures.after_eligible")
    censored = as_int(_need(figures, "after_censored"), "figures.after_censored")
    gain_lots = as_int(_need(figures, "holding_gain_lots"), "figures.holding_gain_lots")
    loss_lots = as_int(_need(figures, "holding_loss_lots"), "figures.holding_loss_lots")
    flat_lots = as_int(_need(figures, "holding_flat_lots"), "figures.holding_flat_lots")
    gap_subjects = as_int(_need(gap, "subjects"), "disposition_gap.subjects")
    btc_n = as_int(_need(narrative, "btc_market_trades"), "narrative.btc_market_trades")
    btc_buys = as_int(_need(narrative, "btc_buys"), "narrative.btc_buys")
    btc_sells = as_int(_need(narrative, "btc_sells"), "narrative.btc_sells")
    btc_weeks = as_int(_need(btc, "price_weeks"), "btc.price_weeks")
    btc_max = as_int(_need(btc, "trades_max"), "btc.trades_max")
    previous_trades = as_int(_need(narrative, "report_first_market_trades"), "report_first_market_trades")
    latest_trades = as_int(_need(narrative, "report_latest_market_trades"), "report_latest_market_trades")
    added = latest_trades - previous_trades
    if added < 0:
        raise AssetError(PRECONDITION_FAILED, "I13 : trades ajoutés négatifs")
    pair_03 = _pair(pairs, "03", "04")
    window_days = [as_int(item["period_days"], "window.period_days") for item in windows]
    window_trades = [as_int(item, "cohort_window_trades") for item in _need(payload, "cohort_window_trades")]
    period_start = str(windows[0]["period_start"])[:10]
    period_end = str(windows[-1]["period_end"])[:10]
    taken = _parse_utc(_need(payload, "copy_finished_at"))
    paris = taken.astimezone(PARIS)
    snapshot_id = f"apc-{paris:%Y%m%d}-{paris:%H%M}"
    day = _parse_utc(sent_at).astimezone(PARIS) if kind == "publie" else paris
    report_id = f"apr-aai-{day:%Y%m%d}-v3"
    taken_iso = taken.strftime("%Y-%m-%dT%H:%M:%SZ")
    created_iso = day.strftime("%Y-%m-%dT%H:%M:%SZ") if kind == "publie" else taken_iso
    median_seconds = _hours_to_seconds(_need(narrative, "habit_gap_hours.median"))
    open_lines = as_int(_need(figures, "median_open_lines"), "figures.median_open_lines")
    largest = as_decimal_text(_need(figures, "median_largest_line_share"))
    follow_median = as_decimal_text(_need(narrative, "after_close_follow.subject_share_median_pct"))
    etabli = as_int(proof.get("établi", proof.get("etabli")), "proof_v3.etabli")
    indicatif = as_int(proof.get("indicatif"), "proof_v3.indicatif")
    non_etabli = as_int(proof.get("non_établi", proof.get("non_etabli")), "proof_v3.non_etabli")
    if etabli + indicatif + non_etabli != 18:
        raise AssetError(PRECONDITION_FAILED, "proof_v3 ne somme pas à 18")

    results = [
        _result(
            "volume", "etabli", "trade", trades,
            f"{trades} trades, achats {_pct_text(buys, trades)} %, ventes {_pct_text(sells, trades)} %",
            COPY_READ, "activite habituelle des joueurs",
            {"buys": buys, "sells": sells},
        ),
        _result(
            "trades_par_sujet", "etabli", "sujet", subjects,
            f"Moyenne {trades_mean}, mediane {trades_median}, maximum {trades_max}",
            COPY_READ, "la moyenne decrit l'activite habituelle",
            {"mean": trades_mean, "median": trades_median, "max": trades_max},
        ),
        _result(
            "ecarts", "etabli", "sujet", subjects,
            f"mediane {median_seconds} secondes, {as_int(_need(trips, 'pair_count'), 'round_trips')} aller-retour",
            COPY_READ, "rythme general des joueurs",
            {
                "median_seconds": median_seconds,
                "round_trip_pairs": as_int(_need(trips, "pair_count"), "round_trips"),
            },
        ),
        _result(
            "memes_sujets", "etabli", "sujet", subjects,
            f"Population fenetre 03 {as_int(windows[2]['subject_count'], 'w3')} ; paire 03-04 presentes {as_int(pair_03['present'], 'present')}",
            "decrit les fenetres de cette copie", "populations comparables",
            {
                "present_03": as_int(pair_03["present"], "present_03"),
                "absent_03": as_int(pair_03["absents"], "absent_03"),
                "subjects_03": as_int(windows[2]["subject_count"], "subjects_03"),
                "present_04": as_int(pair_03["present"], "present_04"),
                "new_04": as_int(pair_03["new"], "new_04"),
                "subjects_04": as_int(windows[3]["subject_count"], "subjects_04"),
            },
        ),
        _result(
            "lots", "etabli", "couple", complete + excluded,
            f"{complete} couples, {closed} lots clos dans {with_closed} couples, {excluded} exclus",
            COPY_READ, "le livre actuel relit le passe",
            {
                "complete": complete,
                "excluded": excluded,
                "closed_slices": closed,
                "pairs_with_closed": with_closed,
                "pairs_without_closed": without_closed,
                "open_slices": open_slices,
            },
        ),
        _result(
            "instantane", "etabli", "portefeuille", subjects,
            f"{open_lines} lignes, plus grosse ligne {largest} du cout",
            "cout, pas valeur de marche", "historique de portefeuille",
            {"open_lines_median": open_lines, "largest_line_share": largest},
        ),
        _result(
            "groupes", "etabli", "groupe", as_int(groups["league_max_members"], "league_max"),
            f"Ligue {as_int(groups['league_max_members'], 'league')}, clan {as_int(groups['clan_max_members'], 'clan')}, rien de publie",
            COPY_READ, "mediane collective",
            {
                "league_max": as_int(groups["league_max_members"], "league"),
                "clan_members": as_int(groups["clan_max_members"], "clan"),
            },
        ),
        _result(
            "cash", "indicatif", "portefeuille", portfolios,
            f"Mediane {as_int(cash['median_pct'], 'median_cash')} % sur {portfolios} portefeuilles",
            "instantane de cette copie", "allocation cible",
            {"all_cash": all_cash, "mixed": mixed, "zero_cash": zero_cash},
        ),
        _result(
            "apres_lot", "indicatif", "lot", eligible,
            f"{followed} lots sur {eligible}. Mediane des sujets {follow_median} %",
            "compte sur cette copie", "effet causal apres cloture",
            {"followed": followed, "eligible": eligible, "censored": censored},
        ),
        _result(
            "duree", "indicatif", "lot", gap_subjects,
            f"+{as_decimal_text(_need(gap, 'median'))} jours sur {gap_subjects} sujets. Hypothese non confirmee",
            f"ecart observe sur {gap_subjects} sujets", "effet de disposition etabli",
            {
                "gain_lots": gain_lots,
                "loss_lots": loss_lots,
                "flat_lots": flat_lots,
                "gap_days": as_decimal_text(_need(gap, "median")),
            },
        ),
        _result(
            "banc_capital", "indicatif", "sujet", bench_subjects,
            f"Gagnant {bench['winner']}. Egalite, pas une superiorite",
            "egalite contre trois references", "meilleure prevision",
            {"days": BENCH_DAYS, "start": holdout_start, "end": holdout_end, "winner": str(bench["winner"])},
        ),
        _result(
            "gains_realisables", "non_etabli", "lot", 0,
            "Cours des positions non vendues manquant",
            "absence de chiffre", "gain latent calcule",
            reason="cours des positions ouvertes absent",
        ),
        _result(
            "reactions", "non_etabli", "trade", prior,
            f"{within_24h} cours a 24 heures",
            "absence de reaction etablie", "les joueurs reagissent aux cours",
            {"prior": prior, "prior_buys": prior_buys, "prior_sells": prior_sells, "within_24h": within_24h},
            reason="serie de cours trop courte avant les decisions",
        ),
        _result(
            "risque", "non_etabli", "portefeuille", 0,
            "Volatilite, drawdown, exposition",
            "absence de chiffre", "profil de risque des joueurs",
            reason="historique de valeur de marche manquant",
        ),
        _result(
            "rang", "non_etabli", "sujet", 0,
            "Aucun historique date",
            "absence de chiffre", "evolution du classement",
            reason="rangs non copies avec vintage",
        ),
        _result(
            "signal_bitcoin", "non_etabli" if btc_weeks < BTC_WEEKS_MIN else "indicatif", "trade", btc_n,
            f"{as_int(btc['price_points'], 'btc.price_points')} points de cours, {btc_weeks} semaine, seuil de {BTC_WEEKS_MIN}",
            "seuil non atteint" if btc_weeks < BTC_WEEKS_MIN else COPY_READ,
            "signal bitcoin",
            {"buys": btc_buys, "sells": btc_sells, "max_subject_trades": btc_max, "price_weeks": btc_weeks},
            reason=None if btc_weeks >= BTC_WEEKS_MIN else f"{btc_weeks} semaine de cours, seuil de {BTC_WEEKS_MIN}",
        ),
        _result(
            "medianes_collectives", "non_etabli" if subjects < THRESHOLD else "etabli", "sujet", subjects,
            f"Seuil de {THRESHOLD} sujets",
            "chiffre non publie" if subjects < THRESHOLD else COPY_READ,
            "comportement collectif",
            reason=None if subjects >= THRESHOLD else f"effectif inferieur au seuil de publication de {THRESHOLD}",
        ),
        _result(
            "deplacement_hebdo", "non_etabli", "rapport", 2,
            "Le rapport ne mesure pas une semaine",
            "trades ajoutes avant la copie", "variation hebdomadaire",
            {"previous_trades": previous_trades, "added": added},
            reason="comparaison a un rapport anterieur, pas a une semaine",
        ),
    ]
    keys = tuple(item["key"] for item in results)
    if keys != KEYS:
        raise AssetError(INPUT_INVALID, "les 18 clés de résultat doivent suivre l'ordre du module 1")

    report = {
        "schema_version": "1",
        "report_id": report_id,
        "type": "AAI",
        "version_label": "v3",
        "structure_version": "12-parties-1",
        "kind": kind,
        "status": kind,
        "language": "fr",
        "protocol_id": "aai-v3-windows-1",
        "created_at": created_iso,
        "snapshot": {
            "snapshot_id": snapshot_id,
            "taken_at": taken_iso,
            "period_start": period_start,
            "period_end": period_end,
            "trades": trades,
            "subjects": subjects,
            "fees_excluded": fees,
            "after_cutoff_excluded": after_cutoff,
            "portfolios": portfolios,
            "capital_bench_subjects": bench_subjects,
            "simulated": True,
        },
        "protocol": {
            "windows_days": window_days,
            "window_trades": window_trades,
            "after_lot_days": 7,
            "publish_threshold_subjects": THRESHOLD,
            "round_trip_hours": 24,
            "quantile": {"method": "percentile_cont", "type": 7},
            "tie_rule": "keep",
        },
        "parts": [{"id": item[0], "title": item[1]} for item in PARTS],
        "results": results,
    }
    if sent_at:
        report["sent_at"] = _parse_utc(sent_at).strftime("%Y-%m-%dT%H:%M:%SZ")
    if reference_report_id:
        report["reference_report_id"] = reference_report_id
    return report


def _pct_text(numerator: int, denominator: int) -> str:
    if denominator == 0:
        raise AssetError(PRECONDITION_FAILED, "dénominateur nul dans un pourcentage")
    ratio = (Decimal(numerator) * Decimal(1000)) / Decimal(denominator)
    value = ratio.to_integral_value(rounding=ROUND_HALF_EVEN) / Decimal(10)
    return format(value, "f")
