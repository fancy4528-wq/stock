"""CLI entrypoints used by Makefile targets."""

from __future__ import annotations

import argparse
import asyncio
import sys
from datetime import date
from pathlib import Path

from sqlalchemy import create_engine, text

from quantagent.shared.config import get_settings


def init_reference_data() -> None:
    """Seed minimal reference rows required after schema init."""
    engine = create_engine(get_settings().database_url, pool_pre_ping=True)
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                INSERT INTO industry_taxonomy (code, name, market, levels)
                VALUES ('sw_2021', '申万行业分类 2021', 'CN', 3)
                ON CONFLICT (code) DO NOTHING
                """
            )
        )
    print("reference data initialized: industry_taxonomy.sw_2021")


def _parse_date(value: str) -> date:
    return date.fromisoformat(value)


def _parse_month(value: str) -> str:
    text = value.strip()
    if len(text) != 7 or text[4] != "-":
        raise argparse.ArgumentTypeError("month must be YYYY-MM")
    year, month = int(text[:4]), int(text[5:])
    if not 1 <= month <= 12:
        raise argparse.ArgumentTypeError("month must be YYYY-MM")
    return f"{year:04d}-{month:02d}"


def _previous_month(today: date) -> str:
    if today.month == 1:
        return f"{today.year - 1}-12"
    return f"{today.year:04d}-{today.month - 1:02d}"


def _run_evaluate_l2(
    *,
    market: str,
    factors_arg: str | None,
    methods_arg: str,
    from_db: bool,
    synthetic: bool,
    horizon: int,
    n_quantiles: int,
    out_dir: Path,
    universe: str = "csi300",
    start: date | None = None,
    end: date | None = None,
    as_of: date | None = None,
    transform: bool = True,
    skip_components: bool = False,
) -> int:
    """L2 equal-weight / IC-weighted blend of L1-admitted factors."""
    from quantagent.quant.evaluation import (
        load_l1_factor_input,
        write_factor_reports,
    )
    from quantagent.quant.features.base import FactorInput
    from quantagent.quant.models.baseline import (
        CSI300_L1_ADMITTED_5Y,
        run_l2_pipeline,
    )
    from quantagent.quant.evaluation.runner import synthetic_price_panel

    methods_raw = [m.strip().lower() for m in methods_arg.split(",") if m.strip()]
    methods = tuple(m for m in methods_raw if m in ("equal", "ic"))
    if not methods:
        print("evaluate-l2: --methods must include equal and/or ic", file=sys.stderr)
        return 2

    if factors_arg:
        codes = [c.strip() for c in factors_arg.split(",") if c.strip()]
    else:
        codes = list(CSI300_L1_ADMITTED_5Y)

    if synthetic and from_db:
        print("evaluate-l2: use only one of --synthetic / --from-db", file=sys.stderr)
        return 2
    if not synthetic and not from_db:
        print("evaluate-l2: require --from-db or --synthetic", file=sys.stderr)
        return 2

    report_notes: list[str] = [
        "L2 baseline: sign-align ranks (flip if IC<0) then equal-weight "
        "and/or |IC|-weighted mean (docs/07-quant-engine.md §5.1).",
        f"Components: {', '.join(codes)}",
        f"Methods: {', '.join(methods)}",
    ]

    if synthetic:
        prices = synthetic_price_panel(n_dates=280, n_names=40, seed=7)
        as_of_panel = prices["trade_date"].max()
        assert isinstance(as_of_panel, date)
        data = FactorInput(prices=prices, as_of=as_of_panel)
        print(f"market={market} mode=synthetic-l2 factors={len(codes)} rows={prices.height}")
        report_notes.append("Panel: built-in synthetic OHLCV (smoke).")
    else:
        start_d = start or date(2021, 10, 14)
        end_d = end or as_of
        if end_d is None:
            engine = create_engine(get_settings().database_url, pool_pre_ping=True)
            with engine.connect() as conn:
                raw_max = conn.execute(text("SELECT max(trade_date) FROM price_daily")).scalar()
            if raw_max is None:
                print("evaluate-l2: price_daily is empty", file=sys.stderr)
                return 2
            end_d = raw_max if isinstance(raw_max, date) else date.fromisoformat(str(raw_max)[:10])
        as_of_d = as_of or end_d
        data = load_l1_factor_input(
            universe=universe,
            start=start_d,
            end=end_d,
            as_of=as_of_d,
        )
        meta = data.meta
        print(
            f"market={market} mode=db-l2 universe={universe} "
            f"rows={meta.get('n_rows')} names={meta.get('n_symbols')} "
            f"start={meta.get('start')} end={meta.get('end')} "
            f"factors={len(codes)}"
        )
        report_notes.append(
            f"Panel: Postgres PIT prices (universe={universe}, start={start_d}, end={end_d})."
        )
        if transform:
            report_notes.append("Transform: MAD → industry/log-mktcap neutralize → rank_pct.")

    results = run_l2_pipeline(
        data,
        codes=codes,
        methods=methods,  # type: ignore[arg-type]
        horizon=horizon,
        n_quantiles=n_quantiles,
        transform=transform,
        evaluate_components=not skip_components,
    )
    ic_means = data.meta.get("l2_ic_means") or {}
    if isinstance(ic_means, dict) and ic_means:
        report_notes.append(
            "Component IC means (weight/sign source): "
            + ", ".join(f"{k}={v:+.4f}" for k, v in ic_means.items())
        )

    paths = write_factor_reports(results, out_dir, notes=report_notes)
    # Retitle index for L2.
    index = out_dir / "README.md"
    if index.exists():
        text_body = index.read_text(encoding="utf-8")
        text_body = text_body.replace(
            "# Factor reports (L1)",
            "# Factor reports (L2 baseline)",
            1,
        )
        index.write_text(text_body, encoding="utf-8")
    print(f"evaluate-l2: wrote {len(paths)} reports → {out_dir}")
    for code in ("l2_equal", "l2_ic"):
        r = results.get(code)
        if r is not None:
            print(
                f"  {code}: IC={r.ic_mean:+.4f} ICIR={r.icir:+.3f} "
                f"t={r.ic_t_stat:+.2f} LS={r.long_short_return:+.4%}"
            )
    return 0


def _run_evaluate_l3(
    *,
    market: str,
    factors_arg: str | None,
    methods_arg: str,
    from_db: bool,
    synthetic: bool,
    horizon: int,
    n_quantiles: int,
    out_dir: Path,
    universe: str = "csi300",
    start: date | None = None,
    end: date | None = None,
    as_of: date | None = None,
    transform: bool = True,
    train_months: int = 36,
    val_months: int = 6,
    test_months: int = 6,
    step_months: int = 6,
    embargo_days: int = 10,
) -> int:
    """L3 walk-forward Ridge / Logistic on L1-admitted factors."""
    from quantagent.quant.evaluation import (
        load_l1_factor_input,
        write_factor_reports,
    )
    from quantagent.quant.features.base import FactorInput
    from quantagent.quant.models.baseline import CSI300_L1_ADMITTED_5Y
    from quantagent.quant.models.linear import run_l3_pipeline
    from quantagent.quant.evaluation.runner import synthetic_price_panel
    from quantagent.quant.training import WalkForwardConfig

    methods_raw = [m.strip().lower() for m in methods_arg.split(",") if m.strip()]
    methods = tuple(m for m in methods_raw if m in ("ridge", "logistic"))
    if not methods:
        print(
            "evaluate-l3: --methods must include ridge and/or logistic",
            file=sys.stderr,
        )
        return 2

    if factors_arg:
        codes = [c.strip() for c in factors_arg.split(",") if c.strip()]
    else:
        codes = list(CSI300_L1_ADMITTED_5Y)

    if synthetic and from_db:
        print("evaluate-l3: use only one of --synthetic / --from-db", file=sys.stderr)
        return 2
    if not synthetic and not from_db:
        print("evaluate-l3: require --from-db or --synthetic", file=sys.stderr)
        return 2

    wf = WalkForwardConfig(
        train_months=train_months,
        val_months=val_months,
        test_months=test_months,
        step_months=step_months,
        embargo_days=embargo_days,
    )
    guard = None
    if not synthetic:
        from quantagent.quant.training import load_holdout_guard

        guard = load_holdout_guard(market)
        wf = wf.model_copy(update={"holdout_start": guard.holdout_start})
    report_notes: list[str] = [
        "L3: walk-forward Ridge / Logistic on L1-admitted rank features "
        "(docs/07-quant-engine.md §5.1 / §6.1).",
        f"Components: {', '.join(codes)}",
        f"Methods: {', '.join(methods)}",
        (
            f"Walk-forward: train={wf.train_months}m val={wf.val_months}m "
            f"test={wf.test_months}m step={wf.step_months}m "
            f"embargo={wf.embargo_days}d"
        ),
    ]
    if guard is not None:
        report_notes.append(
            f"Holdout: folds end before {guard.holdout_start.isoformat()} "
            f"(uses={len(guard.uses())})."
        )

    if synthetic:
        # Long enough for ≥1 fold with default 36/6/6 (need ~4y+).
        prices = synthetic_price_panel(n_dates=1100, n_names=40, seed=7)
        as_of_panel = prices["trade_date"].max()
        assert isinstance(as_of_panel, date)
        data = FactorInput(prices=prices, as_of=as_of_panel)
        print(f"market={market} mode=synthetic-l3 factors={len(codes)} rows={prices.height}")
        report_notes.append("Panel: built-in synthetic OHLCV (smoke).")
    else:
        start_d = start or date(2021, 10, 14)
        end_d = end or as_of
        if end_d is None:
            engine = create_engine(get_settings().database_url, pool_pre_ping=True)
            with engine.connect() as conn:
                raw_max = conn.execute(text("SELECT max(trade_date) FROM price_daily")).scalar()
            if raw_max is None:
                print("evaluate-l3: price_daily is empty", file=sys.stderr)
                return 2
            end_d = raw_max if isinstance(raw_max, date) else date.fromisoformat(str(raw_max)[:10])
        as_of_d = as_of or end_d
        data = load_l1_factor_input(
            universe=universe,
            start=start_d,
            end=end_d,
            as_of=as_of_d,
        )
        meta = data.meta
        print(
            f"market={market} mode=db-l3 universe={universe} "
            f"rows={meta.get('n_rows')} names={meta.get('n_symbols')} "
            f"start={meta.get('start')} end={meta.get('end')} "
            f"factors={len(codes)}"
        )
        report_notes.append(
            f"Panel: Postgres PIT prices (universe={universe}, start={start_d}, end={end_d})."
        )
        if transform:
            report_notes.append("Transform: MAD → industry/log-mktcap neutralize → rank_pct.")

    results = run_l3_pipeline(
        data,
        codes=codes,
        methods=methods,  # type: ignore[arg-type]
        horizon=horizon,
        n_quantiles=n_quantiles,
        transform=transform,
        walk_forward=wf,
        guard=guard,
    )
    l3_meta = data.meta.get("l3") or {}
    if isinstance(l3_meta, dict):
        report_notes.append(
            f"Folds: {l3_meta.get('n_folds')} | "
            f"param_search_count={l3_meta.get('param_search_count')}"
        )

    paths = write_factor_reports(results, out_dir, notes=report_notes)
    index = out_dir / "README.md"
    if index.exists():
        text_body = index.read_text(encoding="utf-8")
        text_body = text_body.replace(
            "# Factor reports (L1)",
            "# Factor reports (L3 linear)",
            1,
        )
        text_body = text_body.replace(
            "Factors evaluated:",
            "Models evaluated:",
            1,
        )
        text_body = text_body.replace(
            "| Factor |",
            "| Model |",
            1,
        )
        text_body = text_body.replace(
            "L1 admission PASS",
            "metric PASS (informational)",
            1,
        )
        index.write_text(text_body, encoding="utf-8")
    print(f"evaluate-l3: wrote {len(paths)} reports → {out_dir}")
    for code in ("l3_ridge", "l3_logistic"):
        r = results.get(code)
        if r is not None:
            print(
                f"  {code}: IC={r.ic_mean:+.4f} ICIR={r.icir:+.3f} "
                f"t={r.ic_t_stat:+.2f} LS={r.long_short_return:+.4%}"
            )
    return 0


def _run_evaluate_l4(
    *,
    market: str,
    factors_arg: str | None,
    from_db: bool,
    synthetic: bool,
    horizon: int,
    n_quantiles: int,
    out_dir: Path,
    universe: str = "csi300",
    start: date | None = None,
    end: date | None = None,
    as_of: date | None = None,
    transform: bool = True,
    train_months: int = 36,
    val_months: int = 6,
    test_months: int = 6,
    step_months: int = 6,
    embargo_days: int = 10,
    compare_l2: bool = True,
) -> int:
    """L4 walk-forward LightGBM on L1-admitted factors."""
    from quantagent.quant.evaluation import (
        load_l1_factor_input,
        write_factor_reports,
    )
    from quantagent.quant.features.base import FactorInput
    from quantagent.quant.models.baseline import CSI300_L1_ADMITTED_5Y
    from quantagent.quant.models.gbdt import run_l4_pipeline
    from quantagent.quant.evaluation.runner import synthetic_price_panel
    from quantagent.quant.training import WalkForwardConfig

    if factors_arg:
        codes = [c.strip() for c in factors_arg.split(",") if c.strip()]
    else:
        codes = list(CSI300_L1_ADMITTED_5Y)

    if synthetic and from_db:
        print("evaluate-l4: use only one of --synthetic / --from-db", file=sys.stderr)
        return 2
    if not synthetic and not from_db:
        print("evaluate-l4: require --from-db or --synthetic", file=sys.stderr)
        return 2

    wf = WalkForwardConfig(
        train_months=train_months,
        val_months=val_months,
        test_months=test_months,
        step_months=step_months,
        embargo_days=embargo_days,
    )
    guard = None
    if not synthetic:
        from quantagent.quant.training import load_holdout_guard

        guard = load_holdout_guard(market)
        wf = wf.model_copy(update={"holdout_start": guard.holdout_start})
    report_notes: list[str] = [
        "L4: walk-forward LightGBM on L1-admitted rank features "
        "(docs/07-quant-engine.md §5.1 / §6.1). Gate: OOS must beat L2.",
        f"Components: {', '.join(codes)}",
        (
            f"Walk-forward: train={wf.train_months}m val={wf.val_months}m "
            f"test={wf.test_months}m step={wf.step_months}m "
            f"embargo={wf.embargo_days}d"
        ),
        "Hyperparams: 3 presets (leaves/lr/min_data/fractions/L2) + early stopping; "
        "select by val Spearman IC.",
    ]
    if guard is not None:
        report_notes.append(
            f"Holdout: folds end before {guard.holdout_start.isoformat()} "
            f"(uses={len(guard.uses())})."
        )

    if synthetic:
        prices = synthetic_price_panel(n_dates=1100, n_names=40, seed=7)
        as_of_panel = prices["trade_date"].max()
        assert isinstance(as_of_panel, date)
        data = FactorInput(prices=prices, as_of=as_of_panel)
        print(f"market={market} mode=synthetic-l4 factors={len(codes)} rows={prices.height}")
        report_notes.append("Panel: built-in synthetic OHLCV (smoke).")
    else:
        start_d = start or date(2021, 10, 14)
        end_d = end or as_of
        if end_d is None:
            engine = create_engine(get_settings().database_url, pool_pre_ping=True)
            with engine.connect() as conn:
                raw_max = conn.execute(text("SELECT max(trade_date) FROM price_daily")).scalar()
            if raw_max is None:
                print("evaluate-l4: price_daily is empty", file=sys.stderr)
                return 2
            end_d = raw_max if isinstance(raw_max, date) else date.fromisoformat(str(raw_max)[:10])
        as_of_d = as_of or end_d
        data = load_l1_factor_input(
            universe=universe,
            start=start_d,
            end=end_d,
            as_of=as_of_d,
        )
        meta = data.meta
        print(
            f"market={market} mode=db-l4 universe={universe} "
            f"rows={meta.get('n_rows')} names={meta.get('n_symbols')} "
            f"start={meta.get('start')} end={meta.get('end')} "
            f"factors={len(codes)}"
        )
        report_notes.append(
            f"Panel: Postgres PIT prices (universe={universe}, start={start_d}, end={end_d})."
        )
        if transform:
            report_notes.append("Transform: MAD → industry/log-mktcap neutralize → rank_pct.")

    results = run_l4_pipeline(
        data,
        codes=codes,
        horizon=horizon,
        n_quantiles=n_quantiles,
        transform=transform,
        walk_forward=wf,
        guard=guard,
        compare_l2=compare_l2,
    )
    l4_meta = data.meta.get("l4") or {}
    if isinstance(l4_meta, dict):
        report_notes.append(
            f"Folds: {l4_meta.get('n_folds')} | "
            f"param_search_count={l4_meta.get('param_search_count')} | "
            f"importance_stability={l4_meta.get('importance_stability')}"
        )
        if l4_meta.get("l2_equal_oos_icir") is not None:
            report_notes.append(
                f"Fair OOS: l4_icir={l4_meta.get('l4_icir'):+.3f} vs "
                f"l2_equal_oos_icir={l4_meta.get('l2_equal_oos_icir'):+.3f} → "
                f"{'beats L2' if l4_meta.get('beats_l2_oos') else 'does not beat L2'}"
            )
        imp = l4_meta.get("mean_importance") or {}
        if isinstance(imp, dict) and imp:
            top = sorted(imp.items(), key=lambda kv: -abs(float(kv[1])))[:5]
            report_notes.append(
                "Mean gain importance: " + ", ".join(f"{k}={v:.1f}" for k, v in top)
            )

    paths = write_factor_reports(results, out_dir, notes=report_notes)
    index = out_dir / "README.md"
    if index.exists():
        text_body = index.read_text(encoding="utf-8")
        text_body = text_body.replace(
            "# Factor reports (L1)",
            "# Factor reports (L4 LightGBM)",
            1,
        )
        text_body = text_body.replace(
            "Factors evaluated:",
            "Models evaluated:",
            1,
        )
        text_body = text_body.replace(
            "| Factor |",
            "| Model |",
            1,
        )
        text_body = text_body.replace(
            "L1 admission PASS",
            "metric PASS (informational)",
            1,
        )
        index.write_text(text_body, encoding="utf-8")
    print(f"evaluate-l4: wrote {len(paths)} reports → {out_dir}")
    for code in ("l4_lgbm", "l2_equal_oos"):
        r = results.get(code)
        if r is not None:
            print(
                f"  {code}: IC={r.ic_mean:+.4f} ICIR={r.icir:+.3f} "
                f"t={r.ic_t_stat:+.2f} LS={r.long_short_return:+.4%}"
            )
    return 0


def _run_evaluate(
    *,
    market: str,
    panel_path: Path | None,
    factors_arg: str | None,
    synthetic: bool,
    from_db: bool,
    compute: bool,
    horizon: int,
    n_quantiles: int,
    out_dir: Path,
    universe: str = "mvp_cn_50",
    start: date | None = None,
    end: date | None = None,
    as_of: date | None = None,
    export_panel: Path | None = None,
    transform: bool = True,
) -> int:
    import polars as pl

    from quantagent.quant.evaluation import (
        cast_panel_floats,
        codes_for_real_l1,
        evaluate_factors,
        export_l1_price_panel,
        load_l1_factor_input,
        run_l1_pipeline,
        synthetic_l1_eval_panel,
        write_factor_reports,
    )
    from quantagent.quant.features.base import FactorInput
    from quantagent.quant.features.registry import ALL_FACTOR_CODES, L1_SYNTHETIC_CODES

    modes = sum([synthetic, from_db, panel_path is not None])
    if modes > 1:
        print(
            "evaluate: use only one of --synthetic / --from-db / --panel",
            file=sys.stderr,
        )
        return 2
    if modes == 0:
        print(
            "evaluate: require --synthetic, --from-db, or --panel",
            file=sys.stderr,
        )
        return 2

    factor_cols: list[str] | None
    if factors_arg:
        factor_cols = [c.strip() for c in factors_arg.split(",") if c.strip()]
    else:
        factor_cols = None

    if synthetic:
        codes = factor_cols if factor_cols is not None else list(L1_SYNTHETIC_CODES)
        panel = synthetic_l1_eval_panel(codes=codes)
        print(f"market={market} mode=synthetic l1_factors={len(codes)} rows={panel.height}")
        results = evaluate_factors(
            panel,
            codes,
            horizon=horizon,
            n_quantiles=n_quantiles,
        )
    elif from_db:
        start_d = start or date(2015, 1, 1)
        end_d = end or as_of
        if end_d is None:
            # Latest trade date in DB for CN calendar / prices.
            engine = create_engine(get_settings().database_url, pool_pre_ping=True)
            with engine.connect() as conn:
                raw_max = conn.execute(text("SELECT max(trade_date) FROM price_daily")).scalar()
            if raw_max is None:
                print("evaluate: price_daily is empty; run make backfill-10y", file=sys.stderr)
                return 2
            end_d = raw_max if isinstance(raw_max, date) else date.fromisoformat(str(raw_max)[:10])
        as_of_d = as_of or end_d
        data = load_l1_factor_input(
            universe=universe,
            start=start_d,
            end=end_d,
            as_of=as_of_d,
        )
        if export_panel is not None:
            export_l1_price_panel(data, export_panel)
            print(f"evaluate: exported price panel → {export_panel}")
        codes, skipped = codes_for_real_l1(data, codes=factor_cols)
        if skipped:
            print(
                f"evaluate: skipping value factors (no valuation_daily / pe-pb-ps): "
                f"{', '.join(skipped)}",
                file=sys.stderr,
            )
        meta = data.meta
        print(
            f"market={market} mode=db+compute universe={universe} "
            f"rows={meta.get('n_rows')} names={meta.get('n_symbols')} "
            f"start={meta.get('start')} end={meta.get('end')} "
            f"factors={len(codes)} has_valuation={meta.get('has_valuation')}"
        )
        results = run_l1_pipeline(
            data,
            codes=codes,
            horizon=horizon,
            n_quantiles=n_quantiles,
            transform=transform,
        )
    else:
        assert panel_path is not None
        panel = cast_panel_floats(pl.read_parquet(panel_path))
        skip = {
            "security_id",
            "symbol",
            "trade_date",
            "close",
            "open",
            "high",
            "low",
            "volume",
            "amount",
            "turnover_rate",
            "pe_ttm",
            "pb",
            "ps_ttm",
            "prev_close",
            "is_limit_up",
            "is_limit_down",
            "is_suspended",
            "industry_code",
            "industry_name",
            "log_mktcap",
            "market_cap",
            "circ_market_cap",
        }
        if compute:
            as_of_panel = panel["trade_date"].max()
            if as_of_panel is None:
                print("evaluate: panel has no trade_date", file=sys.stderr)
                return 2
            if not isinstance(as_of_panel, date):
                as_of_panel = date.fromisoformat(str(as_of_panel)[:10])
            data = FactorInput(prices=panel, as_of=as_of_panel)
            codes, skipped = codes_for_real_l1(
                data,
                codes=factor_cols if factor_cols is not None else list(ALL_FACTOR_CODES),
            )
            if skipped:
                print(
                    f"evaluate: skipping value factors: {', '.join(skipped)}",
                    file=sys.stderr,
                )
            print(f"market={market} mode=parquet+compute rows={panel.height} factors={len(codes)}")
            results = run_l1_pipeline(
                data,
                codes=codes,
                horizon=horizon,
                n_quantiles=n_quantiles,
                transform=transform,
            )
        else:
            if factor_cols is not None:
                codes = factor_cols
            else:
                codes = [c for c in panel.columns if c not in skip and not c.startswith("fwd_")]
            if not codes:
                print("evaluate: no factor columns found; try --compute", file=sys.stderr)
                return 2
            print(f"market={market} mode=parquet rows={panel.height} factors={codes}")
            results = evaluate_factors(
                panel,
                codes,
                horizon=horizon,
                n_quantiles=n_quantiles,
            )

    report_notes: list[str] = []
    if synthetic:
        report_notes.append("Panel: built-in synthetic OHLCV (not market data).")
    elif from_db:
        report_notes.append(
            f"Panel: Postgres `price_daily` via PIT `get_prices_as_of` "
            f"(universe={universe}, start={start or date(2015, 1, 1)}, "
            f"end={end or as_of or 'max(trade_date)'})."
        )
        report_notes.append(
            "Value factors use `valuation_daily` when present "
            "(otherwise ep_ttm / bp / sp_ttm are skipped)."
        )
        report_notes.append(
            "Prices via PIT qfq: last `adjust_factor` with trade_date ≤ bar (factor=1 when none)."
        )
        if transform:
            report_notes.append(
                "Transform: MAD winsorize → industry/log-mktcap neutralize → "
                "rank_pct (per trade_date). Industry = SW L1 @ as_of; "
                "log_mktcap falls back to ln(close*volume/turnover) when "
                "valuation market_cap is null."
            )
        else:
            report_notes.append("Transform: disabled (raw factor values).")
        report_notes.append(
            "Labels: `fwd_ret_*` null when T+1 is limit-up or suspended "
            "(entry untradeable; docs/07-quant-engine.md §4.3)."
        )
    elif panel_path is not None:
        report_notes.append(f"Panel: parquet `{panel_path}` (compute={compute}).")
        if compute:
            report_notes.append(
                "Transform: MAD → neutralize → rank_pct." if transform else "Transform: disabled."
            )

    paths = write_factor_reports(results, out_dir, notes=report_notes)
    n_pass = sum(1 for r in results.values() if r.admission_pass)
    for code, r in results.items():
        status = "PASS" if r.admission_pass else "FAIL"
        print(
            f"  {code:24s}  ic={r.ic_mean:+.4f}  icir={r.icir:+.3f}  "
            f"t={r.ic_t_stat:+.2f}  admission={status}"
        )
    print(f"L1 admission PASS {n_pass}/{len(results)}; wrote {len(paths)} files under {out_dir}")
    return 0


def _load_adjust(df: object, *, source: str, raw_path: Path | None, target_date: date) -> None:
    import polars as pl

    from quantagent.data.loaders import AdjustLoader

    if not isinstance(df, pl.DataFrame):
        raise TypeError("df must be a polars DataFrame")
    result = AdjustLoader().load(
        df,
        source=source,
        raw_path=raw_path,
        target_date=target_date,
    )
    print(
        f"loaded adjust_factor batch_id={result['batch_id']} rows={result['rows_loaded']} "
        f"status={result['status']}"
    )


def _load_valuation(df: object, *, source: str, raw_path: Path | None, target_date: date) -> None:
    import polars as pl

    from quantagent.data.loaders import ValuationLoader

    if not isinstance(df, pl.DataFrame):
        raise TypeError("df must be a polars DataFrame")
    result = ValuationLoader().load(
        df,
        source=source,
        raw_path=raw_path,
        target_date=target_date,
    )
    print(
        f"loaded valuation_daily batch_id={result['batch_id']} rows={result['rows_loaded']} "
        f"status={result['status']}"
    )


def _load_prices(df: object, *, source: str, raw_path: Path | None, target_date: date) -> None:
    import polars as pl

    from quantagent.data.loaders import PriceLoader

    if not isinstance(df, pl.DataFrame):
        raise TypeError("df must be a polars DataFrame")
    result = PriceLoader().load(
        df,
        source=source,
        raw_path=raw_path,
        target_date=target_date,
    )
    print(
        f"loaded batch_id={result['batch_id']} rows={result['rows_loaded']} "
        f"status={result['status']}"
    )


def _load_financials(df: object, *, source: str, raw_path: Path | None, target_date: date) -> None:
    import polars as pl

    from quantagent.data.loaders import FinancialLoader

    if not isinstance(df, pl.DataFrame):
        raise TypeError("df must be a polars DataFrame")
    result = FinancialLoader().load(
        df,
        source=source,
        raw_path=raw_path,
        target_date=target_date,
    )
    print(
        f"loaded financials batch_id={result['batch_id']} rows={result['rows_loaded']} "
        f"status={result['status']}"
    )


def _load_industry(df: object, *, source: str, raw_path: Path | None, target_date: date) -> None:
    import polars as pl

    from quantagent.data.loaders import IndustryLoader

    if not isinstance(df, pl.DataFrame):
        raise TypeError("df must be a polars DataFrame")
    result = IndustryLoader().load(
        df,
        source=source,
        raw_path=raw_path,
        target_date=target_date,
        snapshot_date=target_date,
    )
    print(
        f"loaded industry batch_id={result['batch_id']} rows={result['rows_loaded']} "
        f"industries={result['industries_upserted']} "
        f"memberships={result['memberships_applied']} status={result['status']}"
    )


def _load_calendar(df: object, *, source: str, raw_path: Path | None, target_date: date) -> None:
    import polars as pl

    from quantagent.core.calendar import load_trading_calendar
    from quantagent.data.loaders import CalendarLoader

    if not isinstance(df, pl.DataFrame):
        raise TypeError("df must be a polars DataFrame")
    result = CalendarLoader().load(
        df,
        source=source,
        raw_path=raw_path,
        target_date=target_date,
    )
    load_trading_calendar.cache_clear()
    n_open = int(df.filter(pl.col("is_open")).height) if "is_open" in df.columns else 0
    print(
        f"loaded calendar batch_id={result['batch_id']} rows={result['rows_loaded']} "
        f"open_days={n_open} status={result['status']}"
    )


def _load_news(df: object, *, source: str, raw_path: Path | None, target_date: date) -> None:
    import polars as pl

    from quantagent.data.loaders import NewsLoader

    if not isinstance(df, pl.DataFrame):
        raise TypeError("df must be a polars DataFrame")
    result = NewsLoader().load(
        df,
        source=source,
        raw_path=raw_path,
        target_date=target_date,
    )
    print(
        f"loaded news batch_id={result['batch_id']} rows={result['rows_loaded']} "
        f"status={result['status']}"
    )


async def _ingest_news(
    *,
    feed: str,
    target_date: date,
    archive_root: Path | None,
    load: bool,
) -> None:
    from quantagent.data.collectors.news import (
        ClsNewsCollector,
        EmAnnouncementCollector,
        EmNewsCollector,
    )
    from quantagent.data.normalizers.news import NewsNormalizer

    if feed == "cls":
        collector = ClsNewsCollector(archive_root=archive_root)
    elif feed == "em":
        collector = EmNewsCollector(archive_root=archive_root)
    elif feed == "em_announce":
        collector = EmAnnouncementCollector(archive_root=archive_root)
    else:
        raise SystemExit(f"unsupported news feed={feed!r}")

    batch = await collector.collect(target_date)
    df = NewsNormalizer().normalize(batch)
    print(
        f"collected source={batch.source} dataset={batch.dataset} batch_id={batch.batch_id} "
        f"rows_raw={batch.row_count} rows_norm={df.height} path={batch.raw_path}"
    )
    if df.height:
        cols = [c for c in ("source", "title", "published_at", "related_symbol") if c in df.columns]
        print(df.select(cols).head(5))
    if load and df.height:
        _load_news(df, source=batch.source, raw_path=batch.raw_path, target_date=target_date)


def _run_extract_news(*, limit: int, load: bool) -> int:
    from quantagent.agents.news_extractor import (
        EXTRACTOR_MODEL,
        EXTRACTOR_VERSION,
        RuleNewsExtractor,
    )
    from quantagent.data.loaders import EventLoader

    loader = EventLoader()
    rows = loader.fetch_unextracted_news(limit=limit)
    if not rows:
        print("extract-news: no unextracted news rows")
        return 0

    extractor = RuleNewsExtractor()
    items = []
    for row in rows:
        extraction = extractor.extract(
            title=str(row["title"]),
            body=row.get("body"),
            announce_type=row.get("announce_type"),
            hint_symbol=row.get("related_symbol"),
        )
        items.append((int(row["news_id"]), row["published_at"], extraction))
        print(
            f"  news_id={row['news_id']} type={extraction.event_type} "
            f"relevant={extraction.is_relevant} figs={len(extraction.figures)} "
            f"symbols={extraction.primary_symbols[:3]}"
        )

    if load:
        stats = loader.load_extractions(
            items,
            extractor_model=EXTRACTOR_MODEL,
            extractor_version=EXTRACTOR_VERSION,
        )
        print(f"extract-news loaded events={stats['events']} links={stats['links']}")
    else:
        print(f"extract-news dry-run n={len(items)} (pass --load to persist)")
    return 0


def _run_ingest_chunks(
    *,
    limit: int,
    since: date | None,
    load: bool,
) -> int:
    from quantagent.data.loaders.chunk import ChunkLoader
    from quantagent.knowledge.ingestion.documents import drafts_from_news_row

    loader = ChunkLoader()
    rows = loader.fetch_news_for_chunking(limit=limit, since=since)
    if not rows:
        print("ingest-chunks: no news rows in window")
        return 0
    drafts = []
    for row in rows:
        drafts.extend(drafts_from_news_row(row))
    print(
        f"ingest-chunks news_rows={len(rows)} drafts={len(drafts)} "
        f"embedder={loader._embedder.model_name}"
    )
    if load:
        stats = loader.load_drafts(drafts)
        print(f"ingest-chunks loaded chunks={stats['chunks']}")
    else:
        print("ingest-chunks dry-run (pass --load to persist)")
    return 0


def _run_ingest_reports(
    *,
    pack_path: Path | None,
    load: bool,
    archive: bool,
) -> int:
    from datetime import date as date_cls

    from quantagent.data.collectors.reports.pack import (
        ReportPackCollector,
        default_fixture_pack_path,
        load_report_packs,
    )
    from quantagent.data.loaders.chunk import ChunkLoader
    from quantagent.knowledge.ingestion.documents import drafts_from_report_pack

    path = pack_path or default_fixture_pack_path()
    packs = load_report_packs(path)
    drafts = []
    for pack in packs:
        drafts.extend(drafts_from_report_pack(pack))
    mda_n = sum(1 for d in drafts if d.doc_ref.endswith(":mda"))
    risk_n = sum(1 for d in drafts if d.doc_ref.endswith(":risk"))
    loader = ChunkLoader()
    print(
        f"ingest-reports packs={len(packs)} drafts={len(drafts)} "
        f"mda_chunks={mda_n} risk_chunks={risk_n} "
        f"embedder={loader._embedder.model_name} path={path}"
    )
    if archive:
        import asyncio

        collector = ReportPackCollector(pack_path=path)
        batch = asyncio.run(collector.collect(date_cls.today(), pack_path=path))
        print(f"ingest-reports archived batch_id={batch.batch_id} rows={batch.meta.get('rows')}")
    if load:
        stats = loader.load_drafts(drafts)
        print(f"ingest-reports loaded chunks={stats['chunks']}")
    else:
        print("ingest-reports dry-run (pass --load to persist)")
    return 0


def _run_rag_smoke(
    *,
    query: str,
    as_of: date,
    top_k: int,
) -> int:
    from quantagent.knowledge.retrieval.search import search_chunks_as_of

    hits = search_chunks_as_of(query, as_of=as_of, top_k=top_k)
    print(f"rag-smoke as_of={as_of.isoformat()} query={query!r} hits={len(hits)}")
    for h in hits:
        preview = h.content.replace("\n", " ")[:120]
        print(
            f"  id={h.chunk_id} type={h.doc_type} dist={h.distance:.4f} ref={h.doc_ref} | {preview}"
        )
    return 0


def _run_research_smoke(*, as_of: date, max_stocks: int) -> int:
    import asyncio

    from quantagent.agents.fixtures import sample_research_facts
    from quantagent.agents.orchestrator import Orchestrator
    from quantagent.agents.tools import build_default_tool_registry

    facts = sample_research_facts(as_of)
    # Offline smoke: registry without live RAG/DB (avoids DB/embedder dependency).
    tools = build_default_tool_registry(include_knowledge=False, include_db=False)
    orch = Orchestrator(tools=tools, max_stocks=max_stocks, max_concurrency=4)

    async def _go():
        return await orch.run_daily(facts.as_of, facts.market, facts)

    result = asyncio.run(_go())
    if result.aborted or result.brief is None:
        print(f"research-smoke ABORTED: {result.abort_reason}")
        return 1
    brief = result.brief
    print(
        f"research-smoke as_of={brief.as_of.isoformat()} run_id={brief.run_id} "
        f"regime={brief.regime} sectors={len(brief.sector_ranking)} "
        f"stocks={len(brief.stock_ranking)} stance={brief.allocation_stance.equity_stance}"
    )
    if result.skipped_sectors:
        print(f"  skipped_sectors={result.skipped_sectors}")
    if result.skipped_stocks:
        print(f"  skipped_stocks={result.skipped_stocks}")
    if result.degradations:
        print(f"  degradations={[d.action for d in result.degradations]}")
    print(
        f"  validation agents={len(result.validations)} "
        f"fatal={result.validation_fatal_count} "
        f"untraceable={result.untraceable_figure_count}"
    )
    for row in brief.sector_ranking[:5]:
        print(
            f"  sector#{row.rank} {row.sector_code} {row.sector_name} "
            f"score={row.score:.2f} ({row.sector_type})"
        )
    for row in brief.stock_ranking[:5]:
        print(
            f"  stock#{row.rank} {row.symbol} {row.name} "
            f"score={row.score:.2f} hint={row.action_hint}"
        )
    if brief.inputs_summary.data_quality_note:
        print(f"  quality_note={brief.inputs_summary.data_quality_note}")
    return 0


def _run_research_live(
    *,
    as_of: date | None,
    universe: str,
    max_stocks: int,
    max_industries: int,
    no_knowledge: bool,
    no_llm: bool,
    require_llm: bool = False,
    write_acceptance: bool = False,
) -> int:
    import asyncio

    from quantagent.agents.llm.client import NullLLMClient
    from quantagent.agents.llm.factory import build_llm_client
    from quantagent.agents.orchestrator import run_research_live
    from quantagent.agents.research_acceptance import (
        append_cost_log_gate2_section,
        append_research_validation_log,
        format_gate2_table,
        summarize_research_acceptance,
    )

    if require_llm and no_llm:
        print("research-live: --require-llm conflicts with --no-llm")
        return 2
    if require_llm:
        client = build_llm_client()
        if isinstance(client, NullLLMClient):
            print(
                "research-live: LLM_API_KEY missing/empty; "
                "refusing heuristic fallback (--require-llm). "
                "Set LLM_API_KEY in .env (see .env.example)."
            )
            return 2

    async def _go():
        return await run_research_live(
            as_of=as_of,
            universe=universe,
            max_stocks=max_stocks,
            max_industries=max_industries,
            include_knowledge=not no_knowledge,
            use_llm=not no_llm,
        )

    result, facts = asyncio.run(_go())
    print(
        f"research-live facts as_of={facts.as_of.isoformat()} "
        f"industries={len(facts.industries)} stocks={len(facts.stocks)} "
        f"breadth={facts.n_up}:{facts.n_down} index_ret={facts.index_return_1d:+.4f}"
    )
    summary = summarize_research_acceptance(result, as_of=facts.as_of)
    if result.aborted or result.brief is None:
        print(f"research-live ABORTED: {result.abort_reason}")
        print(format_gate2_table(summary))
        if write_acceptance or require_llm:
            append_research_validation_log(summary)
            append_cost_log_gate2_section(summary)
        return 1
    brief = result.brief
    print(
        f"research-live brief regime={brief.regime} "
        f"sectors={len(brief.sector_ranking)} stocks={len(brief.stock_ranking)} "
        f"stance={brief.allocation_stance.equity_stance} "
        f"llm_usd={result.llm_cost_usd:.4f} llm_enabled={result.llm_enabled}"
    )
    if result.skipped_sectors:
        print(f"  skipped_sectors={result.skipped_sectors}")
    if result.skipped_stocks:
        print(f"  skipped_stocks={result.skipped_stocks}")
    if result.degradations:
        print(f"  degradations={[d.action for d in result.degradations]}")
    print(
        f"  validation agents={len(result.validations)} "
        f"fatal={result.validation_fatal_count} "
        f"untraceable={result.untraceable_figure_count}"
    )
    for row in brief.sector_ranking[:5]:
        print(f"  sector#{row.rank} {row.sector_code} {row.sector_name} score={row.score:.2f}")
    for row in brief.stock_ranking[:5]:
        print(
            f"  stock#{row.rank} {row.symbol} {row.name} "
            f"score={row.score:.2f} hint={row.action_hint}"
        )
    print(format_gate2_table(summary))
    if write_acceptance or require_llm:
        log_path = append_research_validation_log(summary)
        append_cost_log_gate2_section(summary)
        print(f"  acceptance_log={log_path}")
    if require_llm and not summary.overall_pass():
        return 1
    return 0


def _run_positions(
    *,
    action: str,
    path: Path,
    symbol: str | None,
    quantity: float | None,
    avg_cost: float | None,
    entry_date: date | None,
    max_trading_days: int,
) -> int:
    """P2a: show / check / add / remove YAML position book."""
    from quantagent.positions import (
        add_position,
        check_staleness,
        load_position_book,
        remove_position,
        save_position_book,
    )

    if action == "add":
        if not symbol or quantity is None or avg_cost is None:
            print("positions add requires --symbol --quantity --avg-cost", file=sys.stderr)
            return 2
        if path.is_file():
            book = load_position_book(path)
        else:
            from quantagent.positions.types import ManualPositionBook

            book = ManualPositionBook(account=path.stem, as_of=entry_date or date.today())
        book = add_position(
            book,
            symbol=symbol,
            quantity=quantity,
            avg_cost=avg_cost,
            entry_date=entry_date,
        )
        save_position_book(book, path)
        print(f"positions: added {symbol} qty={quantity} cost={avg_cost} → {path}")
        return 0

    if action == "remove":
        if not symbol:
            print("positions remove requires --symbol", file=sys.stderr)
            return 2
        book = load_position_book(path)
        book = remove_position(book, symbol)
        save_position_book(book, path)
        print(f"positions: removed {symbol} → {path}")
        return 0

    book = load_position_book(path)
    print(
        f"positions account={book.account} as_of={book.as_of.isoformat()} "
        f"cash={book.cash:.2f} n={len(book.positions)} watch={len(book.watchlist)}"
    )
    if book.updated_at is not None:
        print(f"  updated_at={book.updated_at.isoformat()}")
    for p in book.positions:
        high = f" high={p.entry_high}" if p.entry_high is not None else ""
        print(
            f"  {p.symbol:12s} qty={p.quantity:10.2f} cost={p.avg_cost:10.4f} "
            f"entry={p.entry_date.isoformat()}{high}" + (f"  {p.name}" if p.name else "")
        )
    for w in book.watchlist:
        tp = f" target={w.target_price}" if w.target_price is not None else ""
        print(f"  watch {w.symbol:12s}{tp}" + (f"  {w.reason or ''}" if w.reason else ""))

    if action in {"check", "show"}:
        open_dates: list[date] | None = None
        try:
            from quantagent.core.calendar import TradingCalendar

            cal = TradingCalendar("CN")
            if not cal.is_empty():
                # Wide window so age_trading_days can count sessions after book day.
                open_dates = cal.trading_days(date(2015, 1, 1), date.today())
        except Exception:  # noqa: BLE001 — offline / empty calendar OK
            open_dates = None
        st = check_staleness(book, max_trading_days=max_trading_days, open_dates=open_dates)
        print(f"  freshness: {st.message}")
        if action == "check" and st.stale:
            return 1
    return 0


def _print_monitor_result(result: object, *, positions_path: Path, label: str) -> None:
    from quantagent.monitor.engine import MonitorOnceResult

    assert isinstance(result, MonitorOnceResult)
    if result.stale_note:
        print(f"WARN {result.stale_note}")
    for n in result.notes:
        print(f"note: {n}")
    print(
        f"{label} positions={positions_path} quotes={len(result.quotes)} "
        f"price={result.ran_price} risk={result.ran_risk} ann={result.ran_announcements} "
        f"news={result.ran_news} l2={result.ran_l2} "
        f"raw={len(result.hits_raw)} sent={len(result.hits_sent)} "
        f"suppressed={len(result.suppressed)}"
    )
    for hit in result.hits_sent:
        print(f"  SEND [{hit.severity}] {hit.code} {hit.symbol}: {hit.message}")
    for hit, reason in result.suppressed:
        print(f"  SKIP [{reason}] {hit.code} {hit.symbol}")
    for d in result.deliveries:
        status = "ok" if d.ok else "FAIL"
        print(f"  deliver/{d.channel} {status}: {d.detail}")
    if not result.hits_raw:
        print("  (no triggers fired)")


def _run_monitor_once(
    *,
    positions_path: Path,
    market: str,
    demo: bool,
    live_spot: bool,
    no_notify: bool,
    skip_announcements: bool,
    skip_news: bool,
    skip_l2: bool,
) -> int:
    """Quotes + announcements + news L1/L2 → triggers → suppress → notify."""
    import asyncio

    from quantagent.monitor.engine import run_monitor_once

    result = asyncio.run(
        run_monitor_once(
            positions_path=positions_path,
            market=market,
            demo=demo and not live_spot,
            notify=not no_notify,
            run_announcements=not skip_announcements,
            run_news=not skip_news,
            run_l2=not skip_l2,
        )
    )
    _print_monitor_result(result, positions_path=positions_path, label="monitor-once")
    return 0


def _run_monitor_loop(
    *,
    positions_path: Path,
    market: str,
    demo: bool,
    live_spot: bool,
    no_notify: bool,
    interval_seconds: float | None,
    max_cycles: int | None,
    ignore_sessions: bool,
) -> int:
    """P2a resident loop (~3 min ticks per schedule.yaml)."""
    import asyncio

    from quantagent.monitor.engine import run_monitor_loop

    def _on_cycle(n: int, result: object) -> None:
        print(f"--- cycle {n} ---")
        _print_monitor_result(result, positions_path=positions_path, label="monitor")

    loop_result = asyncio.run(
        run_monitor_loop(
            positions_path=positions_path,
            market=market,
            demo=demo and not live_spot,
            notify=not no_notify,
            max_cycles=max_cycles,
            interval_seconds=interval_seconds,
            respect_sessions=not ignore_sessions,
            on_cycle=_on_cycle,
        )
    )
    print(f"monitor-loop stopped reason={loop_result.stopped_reason} cycles={loop_result.cycles}")
    return 0


def _run_monitor_funnel_replay(
    *,
    positions_path: Path,
    market: str,
    start: date,
    end: date,
    write_cost_log: Path | None,
    skip_announcements: bool,
    live_llm: bool,
) -> int:
    """Gate 2b: replay D-class funnel over historical sessions; optional cost-log append."""
    from datetime import date as date_cls

    from quantagent.agents.llm.client import NullLLMClient
    from quantagent.agents.llm.factory import build_llm_client
    from quantagent.monitor.funnel.replay import (
        append_cost_log,
        format_cost_log_section,
        replay_funnel,
    )

    llm = build_llm_client(tier="small") if live_llm else NullLLMClient()
    summary = asyncio.run(
        replay_funnel(
            positions_path=positions_path,
            start=start,
            end=end,
            market=market,
            llm=llm,
            run_announcements=not skip_announcements,
        )
    )
    section = format_cost_log_section(summary, generated_on=date_cls.today())
    print(section)
    if write_cost_log is not None:
        append_cost_log(write_cost_log, section)
        print(f"appended {write_cost_log}")
    return 0


async def _ingest_calendar(
    *,
    start: date | None,
    end: date,
    source: str,
    archive_root: Path | None,
    load: bool,
    dual_check: bool,
) -> None:
    import polars as pl

    from quantagent.data.collectors.base import Collector
    from quantagent.data.normalizers.calendar import CalendarNormalizer

    collector: Collector
    if source == "akshare":
        from quantagent.data.collectors.akshare import AkshareCalendarCollector

        collector = AkshareCalendarCollector(archive_root=archive_root)
        batch = await collector.collect(end, start=start, end=end)
    elif source == "baostock":
        from quantagent.data.collectors.baostock import BaostockCalendarCollector

        collector = BaostockCalendarCollector(archive_root=archive_root)
        batch = await collector.collect(end, start=start or date(end.year - 10, 1, 1), end=end)
    else:
        raise SystemExit(f"trading_calendar ingest unsupported source={source!r}")

    df = CalendarNormalizer().normalize(batch, start=start, end=end)
    n_open = int(df.filter(pl.col("is_open")).height) if df.height else 0
    print(
        f"collected source={batch.source} dataset={batch.dataset} batch_id={batch.batch_id} "
        f"rows_raw={batch.row_count} dense={df.height} open_days={n_open} path={batch.raw_path}"
    )
    if df.height:
        print(
            df.filter(pl.col("is_open"))
            .select(["trade_date", "is_open", "prev_trade_date", "next_trade_date"])
            .tail(5)
        )

    if dual_check and source == "akshare":
        from quantagent.data.collectors.baostock import BaostockCalendarCollector
        from quantagent.data.validators.calendar_dual import compare_calendar_open_days

        other = BaostockCalendarCollector(archive_root=archive_root)
        # Compare overlapping window (default last ~2y if start omitted)
        chk_start = start or date(end.year - 2, 1, 1)
        other_batch = await other.collect(end, start=chk_start, end=end)
        other_df = CalendarNormalizer().normalize(other_batch, start=chk_start, end=end)
        dual = compare_calendar_open_days(df, other_df, window_start=chk_start)
        if dual.status == "warn":
            print(f"calendar dual-check WARN: {dual.detail} window=[{chk_start}, {end}]")
            samples = (dual.actual or {}).get("primary_only") or []
            if samples:
                print(f"  akshare_only sample: {samples}")
            samples_b = (dual.actual or {}).get("secondary_only") or []
            if samples_b:
                print(f"  baostock_only sample: {samples_b}")
        else:
            print(f"calendar dual-check OK: {dual.detail} window=[{chk_start}, {end}]")

    if load and df.height:
        _load_calendar(df, source=batch.source, raw_path=batch.raw_path, target_date=end)


def _peer_price_source(source: str) -> str:
    return "baostock" if source == "akshare" else "akshare"


async def _ingest_prices(
    *,
    symbols: list[str],
    start: date,
    end: date,
    source: str,
    archive_root: Path | None,
    load: bool,
    kind: str,
    dual_check: bool = False,
) -> None:
    from quantagent.data.collectors.akshare import AkshareIndexCollector, AksharePriceCollector
    from quantagent.data.collectors.baostock import BaostockPriceCollector
    from quantagent.data.collectors.base import Collector
    from quantagent.data.normalizers.price import PriceNormalizer
    from quantagent.data.ops.price_dual_check import validate_prices_dual

    collector: Collector
    if kind == "index":
        if source != "akshare":
            raise SystemExit("index ingest currently supports --source akshare only")
        collector = AkshareIndexCollector(archive_root=archive_root)
    elif source == "akshare":
        collector = AksharePriceCollector(archive_root=archive_root)
    elif source == "baostock":
        collector = BaostockPriceCollector(archive_root=archive_root)
    else:
        raise SystemExit(f"unsupported source: {source}")

    batch = await collector.collect(end, symbols=symbols, start=start, end=end)
    df = PriceNormalizer().normalize(batch)
    print(
        f"collected source={batch.source} dataset={batch.dataset} batch_id={batch.batch_id} "
        f"rows_raw={batch.row_count} rows_norm={df.height} path={batch.raw_path}"
    )
    if df.height:
        print(df.head(3))

    if dual_check and kind == "price" and df.height:
        peer_src = _peer_price_source(source)
        if peer_src == "akshare":
            peer_collector: Collector = AksharePriceCollector(archive_root=archive_root)
        else:
            peer_collector = BaostockPriceCollector(archive_root=archive_root)
        peer_batch = await peer_collector.collect(end, symbols=symbols, start=start, end=end)
        peer_df = PriceNormalizer().normalize(peer_batch)
        validate_prices_dual(df, peer_df, check_date=end, persist=False)

    if load and df.height:
        _load_prices(df, source=batch.source, raw_path=batch.raw_path, target_date=end)


async def _ingest_adjust_factor(
    *,
    symbols: list[str],
    start: date,
    end: date,
    archive_root: Path | None,
    load: bool,
) -> None:
    from quantagent.data.collectors.baostock import BaostockAdjustCollector
    from quantagent.data.normalizers.adjust import AdjustNormalizer

    collector = BaostockAdjustCollector(archive_root=archive_root)
    batch = await collector.collect(end, symbols=symbols, start=start, end=end)
    df = AdjustNormalizer().normalize(batch)
    print(
        f"collected source={batch.source} dataset={batch.dataset} batch_id={batch.batch_id} "
        f"rows_raw={batch.row_count} rows_norm={df.height} path={batch.raw_path}"
    )
    if df.height:
        print(df.head(3))
    if load and df.height:
        _load_adjust(df, source=batch.source, raw_path=batch.raw_path, target_date=end)


async def _ingest_valuation(
    *,
    symbols: list[str],
    start: date,
    end: date,
    archive_root: Path | None,
    load: bool,
) -> None:
    from quantagent.data.collectors.baostock import BaostockValuationCollector
    from quantagent.data.normalizers.valuation import ValuationNormalizer

    collector = BaostockValuationCollector(archive_root=archive_root)
    batch = await collector.collect(end, symbols=symbols, start=start, end=end)
    df = ValuationNormalizer().normalize(batch)
    print(
        f"collected source={batch.source} dataset={batch.dataset} batch_id={batch.batch_id} "
        f"rows_raw={batch.row_count} rows_norm={df.height} path={batch.raw_path}"
    )
    if df.height:
        print(df.select(["symbol", "trade_date", "pe_ttm", "pb", "ps_ttm"]).head(3))
    if load and df.height:
        _load_valuation(df, source=batch.source, raw_path=batch.raw_path, target_date=end)


async def _ingest_financials(
    *,
    symbols: list[str],
    end: date,
    archive_root: Path | None,
    load: bool,
) -> None:
    from quantagent.data.collectors.akshare import AkshareFinancialCollector
    from quantagent.data.normalizers.financial import FinancialNormalizer

    collector = AkshareFinancialCollector(archive_root=archive_root)
    batch = await collector.collect(end, symbols=symbols)
    df = FinancialNormalizer().normalize(batch)
    print(
        f"collected source={batch.source} dataset={batch.dataset} batch_id={batch.batch_id} "
        f"rows_raw={batch.row_count} rows_norm={df.height} path={batch.raw_path}"
    )
    if df.height:
        preview = df.select(["symbol", "period_end", "period_type", "announced_at", "net_profit"])
        print(preview.head(5))
    if load and df.height:
        _load_financials(df, source=batch.source, raw_path=batch.raw_path, target_date=end)


async def _ingest_industry(
    *,
    symbols: list[str] | None,
    end: date,
    archive_root: Path | None,
    load: bool,
) -> None:
    import polars as pl

    from quantagent.data.collectors.akshare import AkshareIndustryCollector
    from quantagent.data.normalizers.industry import IndustryNormalizer

    collector = AkshareIndustryCollector(archive_root=archive_root)
    kwargs: dict[str, object] = {}
    if symbols:
        kwargs["symbols"] = symbols
    batch = await collector.collect(end, **kwargs)
    df = IndustryNormalizer().normalize(batch)
    n_ind = int(df.filter(pl.col("record_type") == "industry").height) if df.height else 0
    n_mem = int(df.filter(pl.col("record_type") == "membership").height) if df.height else 0
    print(
        f"collected source={batch.source} dataset={batch.dataset} batch_id={batch.batch_id} "
        f"rows_raw={batch.row_count} industries={n_ind} memberships={n_mem} path={batch.raw_path}"
    )
    if n_mem:
        preview = df.filter(pl.col("record_type") == "membership").select(
            ["symbol", "industry_code", "industry_name", "level", "valid_from"]
        )
        print(preview.head(5))
    if load and df.height:
        _load_industry(df, source=batch.source, raw_path=batch.raw_path, target_date=end)


def _replay_normalize(raw_path: Path, *, load: bool, dataset: str) -> None:
    if dataset == "financial_statement":
        from quantagent.data.normalizers.financial import FinancialNormalizer

        df = FinancialNormalizer().normalize_from_archive(raw_path)
        print(f"replayed financial normalize path={raw_path} rows={df.height}")
        if df.height:
            print(df.head(5))
        if load and df.height:
            source = str(df["source"][0]) if "source" in df.columns else "archive"
            _load_financials(df, source=source, raw_path=raw_path, target_date=date.today())
        return

    if dataset == "security_industry":
        from quantagent.data.normalizers.industry import IndustryNormalizer

        df = IndustryNormalizer().normalize_from_archive(raw_path)
        print(f"replayed industry normalize path={raw_path} rows={df.height}")
        if df.height:
            print(df.head(5))
        if load and df.height:
            source = str(df["source"][0]) if "source" in df.columns else "archive"
            _load_industry(df, source=source, raw_path=raw_path, target_date=date.today())
        return

    if dataset == "trading_calendar":
        from quantagent.data.normalizers.calendar import CalendarNormalizer

        df = CalendarNormalizer().normalize_from_archive(raw_path)
        print(f"replayed calendar normalize path={raw_path} rows={df.height}")
        if df.height:
            print(df.head(5))
        if load and df.height:
            source = str(df["source"][0]) if "source" in df.columns else "archive"
            _load_calendar(df, source=source, raw_path=raw_path, target_date=date.today())
        return

    if dataset in {"news", "announcement"}:
        from quantagent.data.normalizers.news import NewsNormalizer

        df = NewsNormalizer().normalize_from_archive(raw_path)
        print(f"replayed news normalize path={raw_path} rows={df.height}")
        if df.height:
            print(df.head(5))
        if load and df.height:
            source = str(df["source"][0]) if "source" in df.columns else "archive"
            _load_news(df, source=source, raw_path=raw_path, target_date=date.today())
        return

    from quantagent.data.normalizers.price import PriceNormalizer

    df = PriceNormalizer().normalize_from_archive(raw_path)
    print(f"replayed normalize path={raw_path} rows={df.height}")
    if df.height:
        print(df.head(5))
    if load and df.height:
        source = str(df["source"][0]) if "source" in df.columns else "archive"
        end_raw = df["trade_date"].max()
        if not isinstance(end_raw, date):
            raise TypeError(f"trade_date.max() returned {type(end_raw)!r}, expected date")
        _load_prices(df, source=source, raw_path=raw_path, target_date=end_raw)


def _run_portfolio_demo(*, market: str, top_n: int, min_score: float) -> int:
    """Synthetic equal-weight + risk check smoke (no DB)."""
    from quantagent.decision.portfolio import (
        CandidateMeta,
        PortfolioConfig,
        build_equal_weight_portfolio,
    )
    from quantagent.decision.portfolio.config import SelectionConfig, WeightingConfig
    from quantagent.decision.risk import RiskEngine, SecurityContext
    from quantagent.decision.risk.types import PortfolioState

    scores = {f"S{i:02d}": 0.95 - i * 0.02 for i in range(25)}
    meta = {
        s: CandidateMeta(
            symbol=s,
            industry=f"I{i % 4}",
            board="main",
            price=20.0 + i,
            avg_amount_20d=80_000_000.0,
        )
        for i, s in enumerate(scores)
    }
    # Force a few exclusions to demonstrate filtering
    meta["S00"] = meta["S00"].model_copy(update={"is_st": True})
    meta["S01"] = meta["S01"].model_copy(update={"is_suspended": True})

    cfg = PortfolioConfig(
        selection=SelectionConfig(top_n=top_n, min_score=min_score),
        weighting=WeightingConfig(method="equal", max_gross_exposure=0.90, min_cash=0.10),
    )
    target = build_equal_weight_portfolio(scores, meta=meta, cfg=cfg)
    print(
        f"market={market} selected={len(target.selected)} "
        f"gross={sum(target.weights.values()):.4f} cash={target.cash_weight:.4f}"
    )
    for sym in target.selected[:10]:
        print(f"  {sym}  w={target.weights[sym]:.4f}  score={scores[sym]:.2f}")
    if target.excluded:
        sample = list(target.excluded.items())[:5]
        print(f"excluded_sample={sample}")

    as_of = date.today()
    ctx = {
        s: SecurityContext(
            symbol=s,
            industry=meta[s].industry,
            board=meta[s].board,
            price=meta[s].price,
            avg_amount_20d=meta[s].avg_amount_20d,
            is_st=meta[s].is_st,
            is_suspended=meta[s].is_suspended,
        )
        for s in target.weights
    }
    state = PortfolioState(as_of=as_of, cash=100_000.0, total_value=1_000_000.0)
    result = RiskEngine().check(target.weights, state, as_of=as_of, context=ctx)
    print(
        f"risk decision={result.decision.value} "
        f"final_names={len(result.final_target)} "
        f"violations={len(result.violations)} hash={result.config_hash}"
    )
    for v in result.violations[:8]:
        print(f"  {v.rule_code}  {v.action}  {v.detail}" + (f"  [{v.symbol}]" if v.symbol else ""))
    return 0


def _synthetic_l2_topn_panel() -> tuple[list[object], dict[date, dict[str, float]], date, date]:
    """Small synthetic panel with a limit-up reject for Gate 4 report smoke."""
    from datetime import timedelta

    from quantagent.execution.broker.simulated import PriceBar

    days: list[date] = []
    cursor = date(2024, 1, 2)
    while len(days) < 8:
        if cursor.weekday() < 5:
            days.append(cursor)
        cursor += timedelta(days=1)

    def bar(symbol: str, day: date, px: float, *, limit_up: bool = False) -> PriceBar:
        return PriceBar(
            symbol=symbol,
            trade_date=day,
            open=px,
            high=px,
            low=px,
            close=px,
            volume=1_000_000,
            is_limit_up=limit_up,
        )

    bars = [
        bar("AAA", days[0], 10.0),
        bar("BBB", days[0], 20.0),
        bar("CCC", days[0], 15.0),
        bar("AAA", days[1], 10.2),
        bar("BBB", days[1], 19.8),
        bar("CCC", days[1], 15.1),
        bar("AAA", days[2], 11.0, limit_up=True),
        bar("BBB", days[2], 19.5),
        bar("CCC", days[2], 15.2),
        bar("AAA", days[3], 10.8),
        bar("BBB", days[3], 19.2),
        bar("CCC", days[3], 15.4),
        bar("AAA", days[4], 10.5),
        bar("BBB", days[4], 19.0),
        bar("CCC", days[4], 15.6),
        bar("AAA", days[5], 10.6),
        bar("BBB", days[5], 19.1),
        bar("CCC", days[5], 15.5),
        bar("AAA", days[6], 10.7),
        bar("BBB", days[6], 19.3),
        bar("CCC", days[6], 15.7),
        bar("AAA", days[7], 10.9),
        bar("BBB", days[7], 19.4),
        bar("CCC", days[7], 15.8),
    ]
    scores = {
        days[0]: {"AAA": 0.9, "BBB": 0.2, "CCC": 0.1},
        days[1]: {"AAA": 0.95, "BBB": 0.1, "CCC": 0.2},  # next open AAA limit-up → reject
        days[2]: {"BBB": 0.9, "CCC": 0.8, "AAA": 0.1},
        days[3]: {"CCC": 0.9, "BBB": 0.5, "AAA": 0.2},
        days[4]: {"BBB": 0.7, "CCC": 0.6, "AAA": 0.3},
        days[5]: {"AAA": 0.4, "BBB": 0.5, "CCC": 0.6},
        days[6]: {"CCC": 0.8, "AAA": 0.5, "BBB": 0.4},
        days[7]: {"AAA": 0.3, "BBB": 0.3, "CCC": 0.3},
    }
    return bars, scores, days[0], days[-1]


def _portfolio_attribution(
    port: object,
    *,
    bars: list[object] | None,
    control_suite: object | None,
    from_db: bool,
    benchmark_symbol: str = "000300.SH",
) -> object | None:
    """Build docs/08 §7 attribution for a portfolio backtest report (best-effort)."""
    from quantagent.evaluation.attribution import attribute_portfolio

    signal_returns: dict[str, float] = {}
    baseline_return: float | None = None
    if control_suite is not None:
        baseline_return = float(control_suite.buy_and_hold)  # type: ignore[attr-defined]
        signal_returns = {
            "equal_weight_pool": float(control_suite.equal_weight_pool),  # type: ignore[attr-defined]
            f"best_single:{control_suite.best_single_factor_code}": (  # type: ignore[attr-defined]
                float(control_suite.best_single_factor)  # type: ignore[attr-defined]
            ),
            "l2_equal": float(control_suite.l2_equal),  # type: ignore[attr-defined]
        }

    bench_dates = None
    bench_equity = None
    industry_map: dict[str, str] = {}
    if from_db:
        try:
            from quantagent.backtest import BuyAndHoldConfig, BuyAndHoldEngine

            bh = BuyAndHoldEngine().run(
                BuyAndHoldConfig(
                    symbol=benchmark_symbol,
                    start=port.start,  # type: ignore[attr-defined]
                    end=port.end,  # type: ignore[attr-defined]
                    apply_constraints=False,
                )
            )
            bench_dates = bh.dates
            bench_equity = bh.equity_curve
            if baseline_return is None:
                baseline_return = float(bh.metrics.total_return)
        except Exception as exc:  # noqa: BLE001 — report still useful without BH
            print(f"attribution: benchmark load failed ({exc})", flush=True)

        symbols: set[str] = set()
        for w in getattr(port, "weights_history", []) or []:
            symbols.update(w)
        if symbols:
            try:
                from quantagent.core.repository.pit import PITRepository

                pit = PITRepository()
                df = pit.get_industry(sorted(symbols), as_of=port.end)  # type: ignore[attr-defined]
                if not df.is_empty() and "symbol" in df.columns:
                    code_col = (
                        "industry_code"
                        if "industry_code" in df.columns
                        else ("industry_name" if "industry_name" in df.columns else None)
                    )
                    if code_col is not None:
                        industry_map = {
                            str(r["symbol"]): str(r[code_col])
                            for r in df.to_dicts()
                            if r.get("symbol") is not None and r.get(code_col) is not None
                        }
            except Exception as exc:  # noqa: BLE001
                print(f"attribution: industry map skipped ({exc})", flush=True)

    try:
        return attribute_portfolio(
            port,  # type: ignore[arg-type]
            bars=bars,  # type: ignore[arg-type]
            benchmark_dates=bench_dates,
            benchmark_equity=bench_equity,
            industry_map=industry_map or None,
            signal_returns=signal_returns or None,
            baseline_return=baseline_return,
        )
    except Exception as exc:  # noqa: BLE001
        print(f"attribution: skipped ({exc})", flush=True)
        return None


def _run_backtest(
    *,
    strategy: str,
    symbol: str,
    factor: str,
    start: date,
    end: date,
    write_baseline: Path | None,
    write_report: Path | None = None,
    top_n: int = 15,
    from_db: bool = False,
    universe: str = "csi300",
    filter_membership: bool = True,
    rebalance: str = "monthly",
    with_controls: bool = False,
    mc_trials: int = 100,
) -> int:
    if strategy == "single_factor":
        from quantagent.backtest.single_factor import (
            SingleFactorBacktest,
            SingleFactorBacktestConfig,
        )

        cfg = SingleFactorBacktestConfig(factor_code=factor)
        result = SingleFactorBacktest().run(cfg)
        print(result.summary)
        print(f"  admission={'PASS' if result.admission_pass else 'FAIL'}")
        for note in result.admission_notes[:6]:
            print(f"  - {note}")
        note_dir = Path("docs/factor-reports")
        note_dir.mkdir(parents=True, exist_ok=True)
        note_path = note_dir / f"{factor}-backtest-note.md"
        note_body = (
            f"# Single-factor backtest note: `{factor}`\n\n"
            f"Generated: {date.today().isoformat()}\n\n"
            f"- IC mean: {result.ic_mean:+.4f}\n"
            f"- Long-short return: {result.long_short_return:+.4%}\n"
            f"- IC sign matches LS sign: **{'yes' if result.signs_match else 'NO'}**\n"
            f"- W6 admission: **{'PASS' if result.admission_pass else 'FAIL'}**\n\n"
            "Proxy: synthetic panel IC long-short used as thin backtest consistency check "
            "(see `SingleFactorBacktest` in `backtest/single_factor.py`).\n"
        )
        note_path.write_text(note_body, encoding="utf-8")
        print(f"wrote {note_path}")
        return 0

    if strategy in {"l2_equal_topn", "portfolio"}:
        from quantagent.backtest.portfolio import L2TopNBacktest, L2TopNConfig
        from quantagent.backtest.report import (
            BiasCheckInputs,
            MatchingAssumptionStatus,
            write_portfolio_backtest_report,
        )

        if from_db:
            from quantagent.backtest.l2_panel import (
                CSI300_L2_BACKTEST_END,
                CSI300_L2_BACKTEST_START,
                build_real_l2_topn_panel,
            )
            from quantagent.quant.training.holdout_guard import load_holdout_guard

            win_start = start if start != date(2015, 1, 1) else CSI300_L2_BACKTEST_START
            # argparse default end is today; clamp to sealed holdout − 1 day.
            win_end = end
            if win_end > CSI300_L2_BACKTEST_END:
                win_end = CSI300_L2_BACKTEST_END
            panel = build_real_l2_topn_panel(
                universe=universe,
                start=win_start,
                end=win_end,
                filter_membership=filter_membership,
            )
            freq = rebalance if rebalance in {"daily", "weekly", "monthly"} else "monthly"
            cfg = L2TopNConfig(
                start=win_start,
                end=win_end,
                top_n=top_n,
                strategy="l2_equal_topn",
                rebalance=freq,  # type: ignore[arg-type]
            )
            guard = load_holdout_guard("CN")

            async def _run_l2_and_controls() -> tuple[object, dict[str, str] | None, object | None]:
                port_inner = await L2TopNBacktest(guard=guard).run(
                    cfg, bars=panel.bars, scores=panel.scores
                )
                port_inner = port_inner.model_copy(
                    update={"notes": [*port_inner.notes, *panel.notes]}
                )
                ctrl_map: dict[str, str] | None = None
                suite_inner: object | None = None
                if with_controls:
                    from quantagent.backtest.controls import run_control_suite

                    suite_inner = await run_control_suite(
                        panel,
                        strategy_return=float(port_inner.total_return),
                        top_n=top_n,
                        rebalance=freq,  # type: ignore[arg-type]
                        mc_trials=mc_trials,
                        guard=guard,
                    )
                    port_inner = port_inner.model_copy(
                        update={"notes": [*port_inner.notes, *suite_inner.notes]}
                    )
                    ctrl_map = suite_inner.as_report_controls()
                    print(
                        "controls: "
                        f"BH={suite_inner.buy_and_hold:+.2%} "
                        f"pool={suite_inner.equal_weight_pool:+.2%} "
                        f"single={suite_inner.best_single_factor:+.2%} "
                        f"p95={suite_inner.random_p95:+.2%} "
                        f"beats_p95={suite_inner.beats_random_p95}",
                        flush=True,
                    )
                return port_inner, ctrl_map, suite_inner

            port, control_map, control_suite = asyncio.run(_run_l2_and_controls())
            portfolio_bars = panel.bars
            from quantagent.backtest.report import default_l2_report_path

            out = write_report or default_l2_report_path(universe, freq)
        else:
            bars, scores, syn_start, syn_end = _synthetic_l2_topn_panel()
            # top_n=1 + daily keeps cash headroom so planted limit-up reject is visible.
            cfg = L2TopNConfig(
                start=syn_start,
                end=syn_end,
                top_n=1,
                strategy="l2_equal_topn",
                rebalance="daily",
            )
            port = asyncio.run(
                L2TopNBacktest().run(cfg, bars=bars, scores=scores)  # type: ignore[arg-type]
            )
            control_map = None
            control_suite = None
            portfolio_bars = bars
            out = write_report or Path("docs/backtest-reports/l2_equal_topn-synthetic.md")

        print(
            f"backtest strategy={port.strategy} window={port.start}..{port.end} "
            f"top_n={port.top_n} rebalance={port.rebalance} "
            f"n_rebalances={port.n_rebalances} n_days={port.n_days}\n"
            f"  total_return={port.total_return:.4%} cagr={port.cagr} "
            f"sortino={port.sortino}\n"
            f"  max_drawdown={port.max_drawdown:.4%} "
            f"mdd_days={port.mdd_duration_days} fees={port.total_fees:.2f}\n"
            f"  worst_month={port.worst_month} turnover={port.turnover_annual} "
            f"volume_share={port.avg_volume_share} capacity={port.capacity_estimate}\n"
            f"  n_unfilled={port.n_unfilled} reject_stats={port.reject_stats}\n"
            f"  matching=unverified (撮合假设未验证)"
        )
        attribution = _portfolio_attribution(
            port,
            bars=portfolio_bars,  # type: ignore[arg-type]
            control_suite=control_suite,
            from_db=from_db,
            benchmark_symbol=symbol or "000300.SH",
        )
        write_portfolio_backtest_report(
            port,
            out,
            matching=MatchingAssumptionStatus(),
            bias=BiasCheckInputs(code_version="dev", param_search_count=0),
            controls=control_map,
            attribution=attribution,
        )
        print(f"wrote {out}")
        if out.parent.name == "backtest-reports":
            from quantagent.reporting.dashboard import refresh_readout

            root = out.parent.parent
            refresh_readout(
                reports_dir=root / "daily-reports",
                shadow_dir=Path("data/shadow"),
                backtests_dir=out.parent,
                out=root / "dashboard" / "index.html",
                agent_eval=root / "agent-eval" / "agent-ic.md",
            )
        return 0

    if strategy != "buy_and_hold":
        print(f"unsupported strategy: {strategy}", file=sys.stderr)
        return 2

    from quantagent.backtest import BuyAndHoldConfig, BuyAndHoldEngine

    bh_result = BuyAndHoldEngine().run(BuyAndHoldConfig(symbol=symbol, start=start, end=end))
    m = bh_result.metrics
    print(
        f"backtest strategy={bh_result.strategy} symbol={bh_result.symbol}\n"
        f"  window={m.start}..{m.end} n_days={m.n_days}\n"
        f"  start_px={m.start_price:.4f} end_px={m.end_price:.4f}\n"
        f"  total_return={m.total_return:.4%} cagr={m.cagr:.4%}\n"
        f"  volatility={m.volatility:.4%} max_drawdown={m.max_drawdown:.4%}\n"
        f"  sharpe={m.sharpe:.3f}\n"
        f"  constraints={bh_result.constraints_applied} "
        f"fees={bh_result.total_fees:.2f} unfilled={len(bh_result.unfilled)}"
    )
    if write_baseline is not None:
        write_baseline.parent.mkdir(parents=True, exist_ok=True)
        body = (
            f"# Baseline Results\n\n"
            f"Generated: {date.today().isoformat()}\n\n"
            f"## Buy&Hold — {bh_result.symbol}\n\n"
            f"| Metric | Value |\n|---|---|\n"
            f"| Window | {m.start} .. {m.end} |\n"
            f"| Trading days | {m.n_days} |\n"
            f"| Start / End price | {m.start_price:.4f} / {m.end_price:.4f} |\n"
            f"| Total return | {m.total_return:.4%} |\n"
            f"| CAGR | {m.cagr:.4%} |\n"
            f"| Volatility (ann.) | {m.volatility:.4%} |\n"
            f"| Max drawdown | {m.max_drawdown:.4%} |\n"
            f"| Sharpe (rf=2%) | {m.sharpe:.3f} |\n"
        )
        write_baseline.write_text(body, encoding="utf-8")
        print(f"wrote {write_baseline}")
    return 0


def _run_report(
    *,
    market: str,
    as_of: date | None,
    out_dir: Path,
    shadow_dir: Path,
    synthetic: bool,
    universe: str,
) -> int:
    from quantagent.reporting.pipeline import run_daily_pipeline

    path = asyncio.run(
        run_daily_pipeline(
            as_of=as_of,
            market=market,
            out_dir=out_dir,
            shadow_dir=shadow_dir,
            synthetic=synthetic,
            write_cost_log=True,
            universe_code=universe,
        )
    )
    mode = "synthetic" if synthetic else "live"
    print(f"wrote {path} (mode={mode})")
    return 0


def _run_agent_eval(
    *,
    shadow_dir: Path,
    prices: Path | None,
    out: Path,
    source: str = "heuristic",
) -> int:
    from quantagent.evaluation.agent import (
        JOURNAL_NAME,
        LLM_JOURNAL_NAME,
        evaluate_agent_scores,
        load_agent_score_days,
        write_agent_eval_report,
    )
    from quantagent.evaluation.agent.evaluate import AgentEvalError

    journal_name = LLM_JOURNAL_NAME if source == "llm" else JOURNAL_NAME
    days = load_agent_score_days(shadow_dir, journal_name=journal_name)
    live_days = [day for day in days if day.origin != "synthetic"]
    if source == "llm":
        from quantagent.reporting.pipeline import llm_ranking_copied_heuristic

        live_days = [day for day in live_days if day.source == "llm"]
        heuristic_days = {
            day.as_of: day.points
            for day in load_agent_score_days(shadow_dir)
            if day.origin != "synthetic"
        }
        live_days = [
            day
            for day in live_days
            if not llm_ranking_copied_heuristic(day.points, heuristic_days.get(day.as_of, []))
        ]
    if not live_days:
        hint = " (copied heuristic days are ignored)" if source == "llm" else ""
        print(
            f"agent-eval: no live scores in {shadow_dir / journal_name}{hint}",
            file=sys.stderr,
        )
        return 1
    if prices is None:
        n_points = sum(len(day.points) for day in live_days)
        print(
            f"agent-eval: journal days={len(live_days)} points={n_points}; "
            "pass --prices to score IC"
        )
        return 0

    import polars as pl

    frame = pl.read_parquet(prices)
    try:
        result = evaluate_agent_scores(live_days, frame)
    except AgentEvalError as exc:
        print(f"agent-eval: {exc}", file=sys.stderr)
        return 1
    path = write_agent_eval_report(result, out)
    ic = "n/a" if result.score_ic_5d is None else f"{result.score_ic_5d:+.4f}"
    print(f"agent-eval: score_ic_5d={ic} ic_days={result.n_ic_days_5d} wrote {path}")
    from quantagent.reporting.dashboard import refresh_readout

    refresh_readout(
        reports_dir=Path("docs/daily-reports"),
        shadow_dir=shadow_dir,
        agent_eval=path,
    )
    return 0


def _run_signal_corr(
    *,
    shadow_dir: Path,
    prices: Path | None,
    out: Path,
    include_synthetic: bool,
) -> int:
    import polars as pl

    from quantagent.evaluation.signals import (
        SignalCorrError,
        check_signal_independence,
        load_signal_score_days,
        write_signal_corr_report,
    )

    frame = pl.read_parquet(prices) if prices is not None else None
    try:
        result = check_signal_independence(
            load_signal_score_days(shadow_dir),
            prices=frame,
            include_synthetic=include_synthetic,
        )
    except SignalCorrError as exc:
        print(f"signal-corr: {exc}", file=sys.stderr)
        return 1
    path = write_signal_corr_report(result, out)
    print(
        f"signal-corr: days={result.n_days} pairs={len(result.pairs)} "
        f"weights_changed={result.weights_changed} wrote {path}"
    )
    return 0


def _run_monthly_review(
    *,
    month: str,
    shadow_dir: Path,
    cost_log: Path,
    prices: Path | None,
    out: Path,
    include_synthetic: bool,
) -> int:
    import polars as pl

    from quantagent.evaluation.agent import evaluate_agent_scores, load_agent_score_days
    from quantagent.evaluation.agent.evaluate import AgentEvalError
    from quantagent.evaluation.review import build_monthly_review, write_monthly_review
    from quantagent.evaluation.signals import SignalCorrError

    frame = None
    agent = None
    agent_note = ""
    if prices is not None:
        frame = pl.read_parquet(prices)
        try:
            agent = evaluate_agent_scores(load_agent_score_days(shadow_dir), frame)
        except AgentEvalError as exc:
            agent_note = f"Agent IC 未算出：{exc}"
    cost_text = cost_log.read_text(encoding="utf-8") if cost_log.is_file() else None
    try:
        review = build_monthly_review(
            month=month,
            shadow_dir=shadow_dir,
            cost_log_text=cost_text,
            prices=frame,
            include_synthetic_signals=include_synthetic,
            agent=agent,
            agent_note=agent_note,
        )
    except SignalCorrError as exc:
        print(f"monthly-review: {exc}", file=sys.stderr)
        return 1
    path = write_monthly_review(review, out)
    print(
        f"monthly-review: {month} shadow_days={sum(row.n_days for row in review.shadows)} "
        f"signal_days={review.signals.n_days} wrote {path}"
    )
    return 0


def _run_dashboard(
    *,
    shadow_dir: Path,
    reports_dir: Path,
    backtests_dir: Path,
    agent_eval: Path,
    out: Path,
) -> int:
    from quantagent.reporting.dashboard import write_dashboard

    path = write_dashboard(
        shadow_dir=shadow_dir,
        reports_dir=reports_dir,
        backtests_dir=backtests_dir,
        out=out,
        agent_eval=agent_eval,
    )
    print(f"dashboard: wrote {path}")
    return 0


def _run_schedule(
    *,
    once: bool,
    as_of: date | None,
    out_dir: Path,
    shadow_dir: Path,
    synthetic: bool,
    universe: str,
    skip_ingest: bool = False,
    skip_seed: bool = False,
    skip_news: bool = False,
) -> int:
    if once:
        from quantagent.scheduler.app import run_once

        path = asyncio.run(
            run_once(
                as_of=as_of,
                out_dir=out_dir,
                shadow_dir=shadow_dir,
                synthetic=synthetic,
                universe_code=universe,
                skip_ingest=skip_ingest,
                skip_seed=skip_seed,
                skip_news=skip_news,
            )
        )
        print(f"schedule --once wrote {path}")
        return 0

    from quantagent.scheduler.app import run_scheduler_blocking

    run_scheduler_blocking(
        out_dir=out_dir,
        shadow_dir=shadow_dir,
        synthetic=synthetic,
        universe_code=universe,
        skip_ingest=skip_ingest,
        skip_seed=skip_seed,
        skip_news=skip_news,
    )
    return 0


def _run_ingest_daily(
    *,
    universe: str,
    as_of: date | None,
    source: str,
    lookback_sessions: int,
) -> int:
    from quantagent.data.ops import refresh_daily_market_data

    result = asyncio.run(
        refresh_daily_market_data(
            as_of=as_of,
            universe_code=universe,
            price_source=source,
            lookback_sessions=lookback_sessions,
        )
    )
    print(
        f"ingest-daily done as_of={result.as_of} symbols={result.n_symbols} "
        f"price_rows={result.price_rows} index_rows={result.index_rows} "
        f"seeded={result.n_seeded} missing={len(result.missing)}"
    )
    return 0


def _run_seed_universe(*, code: str, as_of: date, require_all: bool) -> int:
    from quantagent.core.universe import seed_universe_snapshot

    result = seed_universe_snapshot(code=code, as_of=as_of, require_all=require_all)
    print(
        f"seeded universe={result['code']} as_of={result['as_of']} "
        f"n={result['n_seeded']} missing={len(result['missing'])}"  # type: ignore[arg-type]
    )
    missing = result["missing"]
    if isinstance(missing, list) and missing:
        preview = ", ".join(str(s) for s in missing[:10])
        more = "" if len(missing) <= 10 else f" …(+{len(missing) - 10})"
        print(f"  missing (ingest first): {preview}{more}")
    return 0


def _run_ensure_survivorship(*, code: str) -> int:
    from quantagent.core.universe import ensure_survivorship_probes

    result = ensure_survivorship_probes(code=code)
    print(
        f"survivorship universe={result['code']} n={result['n_ensured']} "
        f"symbols={result['symbols']}"
    )
    return 0


def _run_sync_delist_dates(*, code: str) -> int:
    from sqlalchemy import create_engine

    from quantagent.core.universe.survivorship import (
        apply_delist_records,
        former_members_without_delist_date,
        prune_snapshots_on_or_after_delist,
    )
    from quantagent.data.collectors.baostock.basic import fetch_delist_records

    engine = create_engine(get_settings().database_url, pool_pre_ping=True)
    symbols = former_members_without_delist_date(engine, universe=code)
    print(f"sync-delist-dates universe={code} candidates={len(symbols)}", flush=True)
    records = fetch_delist_records(symbols)
    updated = apply_delist_records(engine, records)
    pruned = prune_snapshots_on_or_after_delist(engine, universe=code)
    print(
        f"sync-delist-dates universe={code} recorded={len(updated)} "
        f"symbols={updated} pruned_snapshots={pruned}",
        flush=True,
    )
    return 0


def _run_check_survivorship(*, code: str, as_of: date, until: date) -> int:
    from quantagent.core.repository.pit import PITRepository
    from quantagent.core.universe.survivorship import (
        SurvivorshipBiasError,
        check_universe_contains_delisted,
    )

    try:
        report = check_universe_contains_delisted(
            PITRepository(),
            name=code,
            as_of=as_of,
            until=until,
        )
    except SurvivorshipBiasError as exc:
        print(f"FAIL {exc}", flush=True)
        return 1
    print(
        f"survivorship universe={report.universe} as_of={report.as_of.isoformat()} "
        f"until={report.until.isoformat()} n_universe={report.n_universe} "
        f"n_later_delisted={len(report.symbols)} symbols={report.symbols}",
        flush=True,
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="quantagent")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init-reference-data", help="Seed taxonomy / reference rows")

    ingest = sub.add_parser("ingest", help="Collect / normalize / optionally load data")
    ingest.add_argument(
        "--symbols",
        required=False,
        help="Comma-separated symbols e.g. 600519.SH,000001.SZ",
    )
    ingest.add_argument("--start", type=_parse_date, default=None)
    ingest.add_argument("--end", type=_parse_date, default=None)
    ingest.add_argument("--daily", action="store_true", help="Use today as start/end")
    ingest.add_argument(
        "--dataset",
        choices=(
            "price_daily",
            "adjust_factor",
            "valuation_daily",
            "financial_statement",
            "index",
            "security_industry",
            "trading_calendar",
            "news",
            "announcement",
        ),
        default="price_daily",
        help="Dataset to ingest (default: price_daily)",
    )
    ingest.add_argument(
        "--source",
        choices=("akshare", "baostock", "cls", "em", "em_announce"),
        default="akshare",
        help="Primary collector (default: akshare)",
    )
    ingest.add_argument(
        "--news-feed",
        choices=("cls", "em", "em_announce"),
        default=None,
        help="News/announcement feed (overrides --source for dataset=news|announcement)",
    )
    ingest.add_argument("--archive-root", type=Path, default=None)
    ingest.add_argument(
        "--from-archive",
        type=Path,
        default=None,
        help="Replay normalize from an existing raw Parquet (no fetch)",
    )
    ingest.add_argument(
        "--load",
        action="store_true",
        help="Validate and write into Postgres",
    )
    ingest.add_argument(
        "--dual-check",
        action="store_true",
        help=(
            "Compare akshare vs baostock: trading_calendar open days; price_daily close (PX_009)"
        ),
    )
    ingest.add_argument(
        "--universe",
        default=None,
        help="Load bootstrap symbols from config/universe (e.g. mvp_cn_50)",
    )

    bt = sub.add_parser("backtest", help="Run backtest strategies")
    bt.add_argument(
        "--strategy",
        default="buy_and_hold",
        help="buy_and_hold | single_factor | l2_equal_topn",
    )
    bt.add_argument(
        "--factor",
        default="mom_20d",
        help="MVP factor code for --strategy single_factor",
    )
    bt.add_argument("--symbol", default="000300.SH", help="Benchmark symbol (default CSI300)")
    bt.add_argument("--start", type=_parse_date, default=date(2015, 1, 1))
    bt.add_argument("--end", type=_parse_date, default=date.today())
    bt.add_argument(
        "--write-baseline",
        type=Path,
        default=None,
        help="Write markdown summary (e.g. docs/baseline-results.md)",
    )
    bt.add_argument(
        "--write-report",
        type=Path,
        default=None,
        help="Write Gate 4 portfolio report (docs/08 §9.2); default for l2_equal_topn",
    )
    bt.add_argument("--top-n", type=int, default=15, help="Top-N for l2_equal_topn")
    bt.add_argument(
        "--rebalance",
        default="monthly",
        choices=["daily", "weekly", "monthly"],
        help="l2_equal_topn cadence (default monthly = Gate 4 primary)",
    )
    bt.add_argument(
        "--from-db",
        action="store_true",
        help="l2_equal_topn: real CSI300 L2 panel (frozen IC signs); else synthetic smoke",
    )
    bt.add_argument(
        "--universe",
        default="csi300",
        help="Universe for --from-db l2_equal_topn (default csi300)",
    )
    bt.add_argument(
        "--no-membership-filter",
        action="store_true",
        help="l2_equal_topn --from-db: score historical union without daily membership filter",
    )
    bt.add_argument(
        "--with-controls",
        action="store_true",
        help="l2_equal_topn --from-db: run §6 controls (BH/pool/single/MC)",
    )
    bt.add_argument(
        "--mc-trials",
        type=int,
        default=100,
        help="Monte Carlo random Top-N trials for --with-controls (default 100)",
    )
    bt.add_argument("--market", default=None)

    feat = sub.add_parser("features", help="List / describe registered factors (P1+P3)")
    feat.add_argument("--market", default="CN")
    feat.add_argument(
        "--list",
        action="store_true",
        default=True,
        help="Print registered factor codes (default)",
    )
    feat.add_argument(
        "--mvp-only",
        action="store_true",
        help="Only list the original 8 MVP factors",
    )

    ev = sub.add_parser(
        "evaluate",
        help="L1 factor IC / quantile evaluation + markdown reports (P3)",
    )
    ev.add_argument("--market", default="CN")
    ev.add_argument(
        "--panel",
        type=Path,
        default=None,
        help="Parquet panel with trade_date, close, and optional factor columns",
    )
    ev.add_argument(
        "--factors",
        default=None,
        help="Comma-separated factor codes (default: all runnable for the mode)",
    )
    ev.add_argument(
        "--synthetic",
        action="store_true",
        help="Evaluate built-in synthetic OHLCV panel (no DB; compute + L1 admit)",
    )
    ev.add_argument(
        "--from-db",
        action="store_true",
        help="Load mvp universe prices from Postgres (PIT get_prices_as_of) then L1",
    )
    ev.add_argument(
        "--universe",
        default="mvp_cn_50",
        help="Universe code for --from-db (default: mvp_cn_50)",
    )
    ev.add_argument(
        "--start",
        type=_parse_date,
        default=None,
        help="Panel start date for --from-db (default: 2015-01-01)",
    )
    ev.add_argument(
        "--end",
        type=_parse_date,
        default=None,
        help="Panel end date for --from-db (default: max price_daily.trade_date)",
    )
    ev.add_argument(
        "--as-of",
        type=_parse_date,
        default=None,
        help="PIT as_of for --from-db (default: --end)",
    )
    ev.add_argument(
        "--export-panel",
        type=Path,
        default=None,
        help="Optional parquet path to cache the DB price panel",
    )
    ev.add_argument(
        "--compute",
        action="store_true",
        help="Compute registered factors from price columns before evaluation",
    )
    ev.add_argument("--horizon", type=int, default=5, help="Forward-return horizon (days)")
    ev.add_argument("--quantiles", type=int, default=5)
    ev.add_argument(
        "--transform",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Cross-section MAD → neutralize → rank_pct before IC (default: on)",
    )
    ev.add_argument(
        "--out",
        type=Path,
        default=Path("docs/factor-reports"),
        help="Directory for markdown reports",
    )

    evl2 = sub.add_parser(
        "evaluate-l2",
        help="L2 equal-weight / IC-weighted blend of L1-admitted factors",
    )
    evl2.add_argument("--market", default="CN")
    evl2.add_argument(
        "--from-db",
        action="store_true",
        help="Load universe prices from Postgres (PIT) then L2",
    )
    evl2.add_argument(
        "--synthetic",
        action="store_true",
        help="Synthetic OHLCV smoke (no DB)",
    )
    evl2.add_argument(
        "--universe",
        default="csi300",
        help="Universe for --from-db (default: csi300)",
    )
    evl2.add_argument(
        "--start",
        type=_parse_date,
        default=None,
        help="Panel start (default: 2021-10-14 for 5y window)",
    )
    evl2.add_argument("--end", type=_parse_date, default=None)
    evl2.add_argument("--as-of", type=_parse_date, default=None)
    evl2.add_argument(
        "--factors",
        default=None,
        help="Comma-separated component codes (default: CSI300 5y L1 admitted 7)",
    )
    evl2.add_argument(
        "--methods",
        default="equal,ic",
        help="Comma-separated: equal, ic (default: both)",
    )
    evl2.add_argument("--horizon", type=int, default=5)
    evl2.add_argument("--quantiles", type=int, default=5)
    evl2.add_argument(
        "--transform",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Cross-section MAD → neutralize → rank_pct (default: on)",
    )
    evl2.add_argument(
        "--skip-components",
        action="store_true",
        help="Only evaluate combo scores (skip per-factor L1 reports)",
    )
    evl2.add_argument(
        "--out",
        type=Path,
        default=Path("docs/factor-reports-csi300-5y-l2"),
        help="Directory for markdown reports",
    )

    evl3 = sub.add_parser(
        "evaluate-l3",
        help="L3 walk-forward Ridge / Logistic on L1-admitted factors",
    )
    evl3.add_argument("--market", default="CN")
    evl3.add_argument(
        "--from-db",
        action="store_true",
        help="Load universe prices from Postgres (PIT) then L3",
    )
    evl3.add_argument(
        "--synthetic",
        action="store_true",
        help="Synthetic OHLCV smoke (no DB)",
    )
    evl3.add_argument(
        "--universe",
        default="csi300",
        help="Universe for --from-db (default: csi300)",
    )
    evl3.add_argument(
        "--start",
        type=_parse_date,
        default=None,
        help="Panel start (default: 2021-10-14 for 5y window)",
    )
    evl3.add_argument("--end", type=_parse_date, default=None)
    evl3.add_argument("--as-of", type=_parse_date, default=None)
    evl3.add_argument(
        "--factors",
        default=None,
        help="Comma-separated component codes (default: CSI300 5y L1 admitted 7)",
    )
    evl3.add_argument(
        "--methods",
        default="ridge,logistic",
        help="Comma-separated: ridge, logistic (default: both)",
    )
    evl3.add_argument("--horizon", type=int, default=5)
    evl3.add_argument("--quantiles", type=int, default=5)
    evl3.add_argument(
        "--transform",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Cross-section MAD → neutralize → rank_pct (default: on)",
    )
    evl3.add_argument("--train-months", type=int, default=36)
    evl3.add_argument("--val-months", type=int, default=6)
    evl3.add_argument("--test-months", type=int, default=6)
    evl3.add_argument("--step-months", type=int, default=6)
    evl3.add_argument(
        "--embargo-days",
        type=int,
        default=10,
        help="Gap after train and after val (default: 10 ≥ horizon)",
    )
    evl3.add_argument(
        "--out",
        type=Path,
        default=Path("docs/factor-reports-csi300-5y-l3"),
        help="Directory for markdown reports",
    )

    evl4 = sub.add_parser(
        "evaluate-l4",
        help="L4 walk-forward LightGBM on L1-admitted factors",
    )
    evl4.add_argument("--market", default="CN")
    evl4.add_argument(
        "--from-db",
        action="store_true",
        help="Load universe prices from Postgres (PIT) then L4",
    )
    evl4.add_argument(
        "--synthetic",
        action="store_true",
        help="Synthetic OHLCV smoke (no DB)",
    )
    evl4.add_argument(
        "--universe",
        default="csi300",
        help="Universe for --from-db (default: csi300)",
    )
    evl4.add_argument(
        "--start",
        type=_parse_date,
        default=None,
        help="Panel start (default: 2021-10-14 for 5y window)",
    )
    evl4.add_argument("--end", type=_parse_date, default=None)
    evl4.add_argument("--as-of", type=_parse_date, default=None)
    evl4.add_argument(
        "--factors",
        default=None,
        help="Comma-separated component codes (default: CSI300 5y L1 admitted 7)",
    )
    evl4.add_argument("--horizon", type=int, default=5)
    evl4.add_argument("--quantiles", type=int, default=5)
    evl4.add_argument(
        "--transform",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Cross-section MAD → neutralize → rank_pct (default: on)",
    )
    evl4.add_argument("--train-months", type=int, default=36)
    evl4.add_argument("--val-months", type=int, default=6)
    evl4.add_argument("--test-months", type=int, default=6)
    evl4.add_argument("--step-months", type=int, default=6)
    evl4.add_argument(
        "--embargo-days",
        type=int,
        default=10,
        help="Gap after train and after val (default: 10 ≥ horizon)",
    )
    evl4.add_argument(
        "--compare-l2",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Also evaluate walk-forward L2 equal OOS as fair baseline (default: on)",
    )
    evl4.add_argument(
        "--out",
        type=Path,
        default=Path("docs/factor-reports-csi300-5y-l4"),
        help="Directory for markdown reports",
    )

    pf = sub.add_parser(
        "portfolio",
        help="Equal-weight Top-N + risk check demo (W7; synthetic, no DB)",
    )
    pf.add_argument("--market", default="CN")
    pf.add_argument("--top-n", type=int, default=15)
    pf.add_argument("--min-score", type=float, default=0.55)

    report = sub.add_parser(
        "report",
        help="Generate daily markdown report + shadow step (synthetic or live PIT)",
    )
    report.add_argument("--market", default="CN")
    report.add_argument("--as-of", type=_parse_date, default=None)
    report.add_argument(
        "--out",
        type=Path,
        default=Path("docs/daily-reports"),
        help="Directory for daily markdown",
    )
    report.add_argument(
        "--shadow-dir",
        type=Path,
        default=Path("data/shadow"),
        help="Append-only shadow journal directory",
    )
    report.add_argument(
        "--universe",
        default="mvp_cn_50",
        help="Universe code for live mode (default: mvp_cn_50)",
    )
    report_mode = report.add_mutually_exclusive_group()
    report_mode.add_argument(
        "--synthetic",
        action="store_true",
        help="Use synthetic demo bundle (default if neither flag set)",
    )
    report_mode.add_argument(
        "--live",
        action="store_true",
        help="Build report from PITRepository (requires ingest + seed-universe)",
    )

    agent_eval = sub.add_parser(
        "agent-eval",
        help="Agent score IC and confidence calibration from the forward journal",
    )
    agent_eval.add_argument(
        "--shadow-dir",
        type=Path,
        default=Path("data/shadow"),
        help="Directory containing agent_scores.jsonl",
    )
    agent_eval.add_argument(
        "--prices",
        type=Path,
        default=None,
        help="Parquet with symbol, trade_date, close (optional limit flags)",
    )
    agent_eval.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Markdown report path (written only when --prices is set)",
    )
    agent_eval.add_argument(
        "--source",
        choices=("heuristic", "llm"),
        default="heuristic",
        help="heuristic reads agent_scores.jsonl; llm reads agent_scores_llm.jsonl",
    )

    dashboard = sub.add_parser(
        "dashboard",
        help="Write the read-only static HTML dashboard (reports, shadow, backtests)",
    )
    dashboard.add_argument("--shadow-dir", type=Path, default=Path("data/shadow"))
    dashboard.add_argument("--reports-dir", type=Path, default=Path("docs/daily-reports"))
    dashboard.add_argument("--backtests-dir", type=Path, default=Path("docs/backtest-reports"))
    dashboard.add_argument(
        "--agent-eval",
        type=Path,
        default=Path("docs/agent-eval/agent-ic.md"),
        help="Optional Agent IC markdown; omitted from the page when missing",
    )
    dashboard.add_argument("--out", type=Path, default=Path("docs/dashboard/index.html"))

    signal_corr = sub.add_parser(
        "signal-corr",
        help="Spearman correlation of recorded factor / quant / stock scores (docs/08 §7.3)",
    )
    signal_corr.add_argument("--shadow-dir", type=Path, default=Path("data/shadow"))
    signal_corr.add_argument(
        "--prices",
        type=Path,
        default=None,
        help="Optional parquet (symbol, trade_date, close) for standalone IC",
    )
    signal_corr.add_argument(
        "--out",
        type=Path,
        default=Path("docs/reviews/signal-corr.md"),
    )
    signal_corr.add_argument(
        "--include-synthetic",
        action="store_true",
        help="Include synthetic daily-report rows (default: live only)",
    )

    monthly = sub.add_parser(
        "monthly-review",
        help="Monthly self-evaluation from shadow, signal, agent, and cost journals",
    )
    monthly.add_argument(
        "--month",
        type=_parse_month,
        default=_previous_month(date.today()),
        help="Calendar month YYYY-MM (default: previous month)",
    )
    monthly.add_argument("--shadow-dir", type=Path, default=Path("data/shadow"))
    monthly.add_argument("--cost-log", type=Path, default=Path("docs/cost-log.md"))
    monthly.add_argument(
        "--prices",
        type=Path,
        default=None,
        help="Optional parquet used to recompute Agent IC and signal IC",
    )
    monthly.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Markdown path (default: docs/reviews/YYYY-MM.md)",
    )
    monthly.add_argument(
        "--include-synthetic",
        action="store_true",
        help="Include synthetic signal rows in the correlation section",
    )

    sched = sub.add_parser(
        "schedule",
        help="APScheduler daily live pipeline (ingest→seed→report; A4)",
    )
    sched.add_argument(
        "--once",
        action="store_true",
        help="Run one pipeline iteration and exit",
    )
    sched.add_argument("--as-of", type=_parse_date, default=None)
    sched.add_argument("--out", type=Path, default=Path("docs/daily-reports"))
    sched.add_argument("--shadow-dir", type=Path, default=Path("data/shadow"))
    sched.add_argument("--universe", default="mvp_cn_50")
    sched.add_argument(
        "--skip-ingest",
        action="store_true",
        help="Live mode: skip price/index refresh (report+seed only)",
    )
    sched.add_argument(
        "--skip-seed",
        action="store_true",
        help="Live mode: skip universe_snapshot seed",
    )
    sched.add_argument(
        "--skip-news",
        action="store_true",
        help="Live mode: skip news/announcement ingest + event extract",
    )
    sched_mode = sched.add_mutually_exclusive_group()
    sched_mode.add_argument(
        "--synthetic",
        action="store_true",
        help="Synthetic report-only job (no ingest)",
    )
    sched_mode.add_argument(
        "--live",
        action="store_true",
        help="Live chain (default): ingest→news→seed→report",
    )

    ingest_daily = sub.add_parser(
        "ingest-daily",
        help="Incremental universe+index ingest and seed (A4 refresh step)",
    )
    ingest_daily.add_argument("--universe", default="mvp_cn_50")
    ingest_daily.add_argument("--as-of", type=_parse_date, default=None)
    ingest_daily.add_argument(
        "--source",
        choices=("akshare", "baostock"),
        default="baostock",
        help="Equity price source (index always uses akshare)",
    )
    ingest_daily.add_argument(
        "--lookback-sessions",
        type=int,
        default=3,
        help="How many sessions to re-pull (default 3)",
    )

    seed_u = sub.add_parser(
        "seed-universe",
        help="Seed universe + snapshot from config/universe (symbols must exist in security)",
    )
    seed_u.add_argument("--universe", default="mvp_cn_50")
    seed_u.add_argument(
        "--as-of",
        type=_parse_date,
        required=True,
        help="Snapshot date (use a trade date present in price_daily)",
    )
    seed_u.add_argument(
        "--require-all",
        action="store_true",
        help="Fail if any bootstrap symbol is missing from security",
    )

    surv = sub.add_parser(
        "ensure-survivorship",
        help="Upsert delisted survivorship probe securities (not in bootstrap)",
    )
    surv.add_argument("--universe", default="mvp_cn_50")

    sync_delist = sub.add_parser(
        "sync-delist-dates",
        help="Fill delist_date for former universe members baostock marks delisted",
    )
    sync_delist.add_argument("--universe", default="csi300")

    check_surv = sub.add_parser(
        "check-survivorship",
        help="Fail unless a historical snapshot contains a name that delists later",
    )
    check_surv.add_argument("--universe", default="csi300")
    check_surv.add_argument("--as-of", type=_parse_date, required=True)
    check_surv.add_argument("--until", type=_parse_date, required=True)

    extract_news = sub.add_parser(
        "extract-news",
        help="Rule_v1 NewsExtractor on unextracted news → event / event_security",
    )
    extract_news.add_argument("--limit", type=int, default=100)
    extract_news.add_argument(
        "--load",
        action="store_true",
        help="Persist extractions into event / event_security",
    )

    ingest_chunks = sub.add_parser(
        "ingest-chunks",
        help="P2 RAG: slice news/announcements → document_chunk (+ embed)",
    )
    ingest_chunks.add_argument("--limit", type=int, default=200)
    ingest_chunks.add_argument(
        "--since",
        type=_parse_date,
        default=None,
        help="Only news with published_at >= this date (default: last 30d)",
    )
    ingest_chunks.add_argument(
        "--load",
        action="store_true",
        help="Persist chunks into document_chunk",
    )

    ingest_reports = sub.add_parser(
        "ingest-reports",
        help="P2 K2: MD&A + risk-factor packs → document_chunk (visible_at=disclose)",
    )
    ingest_reports.add_argument(
        "--pack",
        type=Path,
        default=None,
        help="JSONL/JSON report pack path (default: tests/fixtures/reports/k2_packs.jsonl)",
    )
    ingest_reports.add_argument(
        "--load",
        action="store_true",
        help="Persist chunks into document_chunk",
    )
    ingest_reports.add_argument(
        "--archive",
        action="store_true",
        help="Also write RawBatch parquet under data/raw",
    )

    rag_smoke = sub.add_parser(
        "rag-smoke",
        help="P2 RAG: embed query + search_chunks_as_of smoke print",
    )
    rag_smoke.add_argument("--query", required=True)
    rag_smoke.add_argument(
        "--as-of",
        type=_parse_date,
        default=None,
        help="PIT as_of date (default: today)",
    )
    rag_smoke.add_argument("--top-k", type=int, default=5)

    research_smoke = sub.add_parser(
        "research-smoke",
        help="P2 multi-Agent skeleton: Macro/Sector/Stock/Chief via Orchestrator",
    )
    research_smoke.add_argument(
        "--as-of",
        type=_parse_date,
        default=None,
        help="as_of date for fixture facts (default: 2026-09-12 sample)",
    )
    research_smoke.add_argument("--max-stocks", type=int, default=10)

    research_live = sub.add_parser(
        "research-live",
        help="P2 research DAG on live PIT ResearchFacts + DB tools",
    )
    research_live.add_argument("--as-of", type=_parse_date, default=None)
    research_live.add_argument("--universe", default="mvp_cn_50")
    research_live.add_argument("--max-stocks", type=int, default=15)
    research_live.add_argument("--max-industries", type=int, default=5)
    research_live.add_argument(
        "--no-knowledge",
        action="store_true",
        help="Skip search_knowledge (no embedder/DB chunk dependency)",
    )
    research_live.add_argument(
        "--no-llm",
        action="store_true",
        help="Force heuristic-only (ignore LLM_API_KEY)",
    )
    research_live.add_argument(
        "--require-llm",
        action="store_true",
        help="Fail if LLM_API_KEY missing; write Gate 2 acceptance log",
    )
    research_live.add_argument(
        "--write-acceptance",
        action="store_true",
        help="Append docs/research-validation-log.md + Gate 2 cost-log section",
    )

    positions = sub.add_parser(
        "positions",
        help="P2a: manage YAML position book (show/check/add/remove)",
    )
    positions.add_argument(
        "action",
        choices=["show", "check", "add", "remove"],
        help="show=list, check=staleness (exit 1 if stale), add/remove lots",
    )
    positions.add_argument(
        "--file",
        type=Path,
        default=Path("data/positions/example_cn.yaml"),
        help="Position YAML path",
    )
    positions.add_argument("--symbol", default=None)
    positions.add_argument("--quantity", type=float, default=None)
    positions.add_argument("--avg-cost", type=float, default=None)
    positions.add_argument("--entry-date", type=_parse_date, default=None)
    positions.add_argument(
        "--max-trading-days",
        type=int,
        default=5,
        help="Staleness threshold in trading sessions (default 5)",
    )

    monitor_once = sub.add_parser(
        "monitor-once",
        help="price+risk+announcement+news L1/L2 → suppress → notify",
    )
    monitor_once.add_argument(
        "--positions",
        type=Path,
        default=Path("data/positions/example_cn.yaml"),
    )
    monitor_once.add_argument("--market", default="CN")
    monitor_once.add_argument(
        "--demo",
        action="store_true",
        help="Synthetic quotes + sample announcement/news (default if --live-spot not set)",
    )
    monitor_once.add_argument(
        "--live-spot",
        action="store_true",
        help="Fetch East Money ulist / akshare spot for holdings+watchlist",
    )
    monitor_once.add_argument(
        "--no-notify",
        action="store_true",
        help="Skip notifier (still records suppression state if hits allowed)",
    )
    monitor_once.add_argument(
        "--skip-announcements",
        action="store_true",
        help="Skip C-class announcement triggers",
    )
    monitor_once.add_argument(
        "--skip-news",
        action="store_true",
        help="Skip D-class news L1 filter",
    )
    monitor_once.add_argument(
        "--skip-l2",
        action="store_true",
        help="Skip L2 small-model triage (keep L1 news hits as-is)",
    )

    monitor_loop = sub.add_parser(
        "monitor-loop",
        help="P2a resident monitor (~3 min); Ctrl+C to stop",
    )
    monitor_loop.add_argument(
        "--positions",
        type=Path,
        default=Path("data/positions/example_cn.yaml"),
    )
    monitor_loop.add_argument("--market", default="CN")
    monitor_loop.add_argument(
        "--demo",
        action="store_true",
        help="Synthetic quotes + sample announcement",
    )
    monitor_loop.add_argument(
        "--live-spot",
        action="store_true",
        help="Live spot quotes (and DB announcements)",
    )
    monitor_loop.add_argument("--no-notify", action="store_true")
    monitor_loop.add_argument(
        "--interval",
        type=float,
        default=None,
        help="Override sleep seconds (default: schedule.yaml price interval)",
    )
    monitor_loop.add_argument(
        "--max-cycles",
        type=int,
        default=None,
        help="Stop after N cycles (default: run until Ctrl+C)",
    )
    monitor_loop.add_argument(
        "--ignore-sessions",
        action="store_true",
        help="Run price/risk even outside cash session (for soak tests)",
    )

    funnel_replay = sub.add_parser(
        "monitor-funnel-replay",
        help="Gate 2b: replay news L1/L2/L3 over historical CN sessions",
    )
    funnel_replay.add_argument(
        "--positions",
        type=Path,
        default=Path("data/positions/example_cn.yaml"),
    )
    funnel_replay.add_argument("--market", default="CN")
    funnel_replay.add_argument("--start", type=_parse_date, default=date(2026, 9, 2))
    funnel_replay.add_argument("--end", type=_parse_date, default=date(2026, 9, 30))
    funnel_replay.add_argument(
        "--write-cost-log",
        type=Path,
        nargs="?",
        const=Path("docs/cost-log.md"),
        default=None,
        help="Append markdown section to cost-log (default path if flag has no value)",
    )
    funnel_replay.add_argument(
        "--skip-announcements",
        action="store_true",
        help="News funnel only (still counts L3 from news deep flags)",
    )
    funnel_replay.add_argument(
        "--live-llm",
        action="store_true",
        help="Call configured small/medium models (default: NullLLM heuristic, $0)",
    )

    args = parser.parse_args(argv)

    if args.command == "init-reference-data":
        init_reference_data()
        return 0

    if args.command == "backtest":
        return _run_backtest(
            strategy=args.strategy,
            symbol=args.symbol,
            factor=args.factor,
            start=args.start,
            end=args.end,
            write_baseline=args.write_baseline,
            write_report=getattr(args, "write_report", None),
            top_n=int(getattr(args, "top_n", 15) or 15),
            from_db=bool(getattr(args, "from_db", False)),
            universe=str(getattr(args, "universe", "csi300") or "csi300"),
            filter_membership=not bool(getattr(args, "no_membership_filter", False)),
            rebalance=str(getattr(args, "rebalance", "monthly") or "monthly"),
            with_controls=bool(getattr(args, "with_controls", False)),
            mc_trials=int(getattr(args, "mc_trials", 100) or 100),
        )

    if args.command == "features":
        from quantagent.quant.features import ALL_FACTORS, MVP_FACTORS, list_factors

        catalog = MVP_FACTORS if getattr(args, "mvp_only", False) else ALL_FACTORS
        print(f"market={args.market} factors={len(catalog)}")
        for factor in list_factors():
            if factor.code not in catalog:
                continue
            tag = "mvp" if factor.code in MVP_FACTORS else "p3"
            print(
                f"  {factor.code:24s}  [{tag}]  category={factor.category:12s}  "
                f"lookback={factor.lookback_days:3d}  v={factor.version}  - {factor.name}"
            )
        return 0

    if args.command == "evaluate":
        return _run_evaluate(
            market=args.market,
            panel_path=args.panel,
            factors_arg=args.factors,
            synthetic=bool(args.synthetic),
            from_db=bool(getattr(args, "from_db", False)),
            compute=bool(getattr(args, "compute", False)),
            horizon=args.horizon,
            n_quantiles=args.quantiles,
            out_dir=args.out,
            universe=str(getattr(args, "universe", "mvp_cn_50")),
            start=getattr(args, "start", None),
            end=getattr(args, "end", None),
            as_of=getattr(args, "as_of", None),
            export_panel=getattr(args, "export_panel", None),
            transform=bool(getattr(args, "transform", True)),
        )

    if args.command == "evaluate-l2":
        return _run_evaluate_l2(
            market=args.market,
            factors_arg=args.factors,
            methods_arg=str(args.methods),
            from_db=bool(args.from_db),
            synthetic=bool(args.synthetic),
            horizon=args.horizon,
            n_quantiles=args.quantiles,
            out_dir=args.out,
            universe=str(args.universe),
            start=args.start,
            end=args.end,
            as_of=args.as_of,
            transform=bool(args.transform),
            skip_components=bool(args.skip_components),
        )

    if args.command == "evaluate-l3":
        return _run_evaluate_l3(
            market=args.market,
            factors_arg=args.factors,
            methods_arg=str(args.methods),
            from_db=bool(args.from_db),
            synthetic=bool(args.synthetic),
            horizon=args.horizon,
            n_quantiles=args.quantiles,
            out_dir=args.out,
            universe=str(args.universe),
            start=args.start,
            end=args.end,
            as_of=args.as_of,
            transform=bool(args.transform),
            train_months=int(args.train_months),
            val_months=int(args.val_months),
            test_months=int(args.test_months),
            step_months=int(args.step_months),
            embargo_days=int(args.embargo_days),
        )

    if args.command == "evaluate-l4":
        return _run_evaluate_l4(
            market=args.market,
            factors_arg=args.factors,
            from_db=bool(args.from_db),
            synthetic=bool(args.synthetic),
            horizon=args.horizon,
            n_quantiles=args.quantiles,
            out_dir=args.out,
            universe=str(args.universe),
            start=args.start,
            end=args.end,
            as_of=args.as_of,
            transform=bool(args.transform),
            train_months=int(args.train_months),
            val_months=int(args.val_months),
            test_months=int(args.test_months),
            step_months=int(args.step_months),
            embargo_days=int(args.embargo_days),
            compare_l2=bool(args.compare_l2),
        )

    if args.command == "portfolio":
        return _run_portfolio_demo(
            market=args.market,
            top_n=args.top_n,
            min_score=args.min_score,
        )

    if args.command == "seed-universe":
        return _run_seed_universe(
            code=args.universe,
            as_of=args.as_of,
            require_all=args.require_all,
        )

    if args.command == "ensure-survivorship":
        return _run_ensure_survivorship(code=args.universe)

    if args.command == "sync-delist-dates":
        return _run_sync_delist_dates(code=args.universe)

    if args.command == "check-survivorship":
        return _run_check_survivorship(
            code=args.universe,
            as_of=args.as_of,
            until=args.until,
        )

    if args.command == "extract-news":
        return _run_extract_news(limit=int(args.limit), load=bool(args.load))

    if args.command == "ingest-chunks":
        return _run_ingest_chunks(
            limit=int(args.limit),
            since=args.since,
            load=bool(args.load),
        )

    if args.command == "ingest-reports":
        return _run_ingest_reports(
            pack_path=args.pack,
            load=bool(args.load),
            archive=bool(args.archive),
        )

    if args.command == "rag-smoke":
        as_of = args.as_of or date.today()
        return _run_rag_smoke(
            query=str(args.query),
            as_of=as_of,
            top_k=int(args.top_k),
        )

    if args.command == "research-smoke":
        as_of = args.as_of or date(2026, 9, 12)
        return _run_research_smoke(as_of=as_of, max_stocks=int(args.max_stocks))

    if args.command == "research-live":
        return _run_research_live(
            as_of=args.as_of,
            universe=str(args.universe),
            max_stocks=int(args.max_stocks),
            max_industries=int(args.max_industries),
            no_knowledge=bool(args.no_knowledge),
            no_llm=bool(args.no_llm),
            require_llm=bool(args.require_llm),
            write_acceptance=bool(args.write_acceptance),
        )

    if args.command == "positions":
        return _run_positions(
            action=str(args.action),
            path=Path(args.file),
            symbol=args.symbol,
            quantity=args.quantity,
            avg_cost=args.avg_cost,
            entry_date=args.entry_date,
            max_trading_days=int(args.max_trading_days),
        )

    if args.command == "monitor-once":
        # Default to demo when neither flag set (safe offline).
        demo = bool(args.demo) or not bool(args.live_spot)
        return _run_monitor_once(
            positions_path=Path(args.positions),
            market=str(args.market),
            demo=demo,
            live_spot=bool(args.live_spot),
            no_notify=bool(args.no_notify),
            skip_announcements=bool(args.skip_announcements),
            skip_news=bool(args.skip_news),
            skip_l2=bool(args.skip_l2),
        )

    if args.command == "monitor-loop":
        demo = bool(args.demo) or not bool(args.live_spot)
        return _run_monitor_loop(
            positions_path=Path(args.positions),
            market=str(args.market),
            demo=demo,
            live_spot=bool(args.live_spot),
            no_notify=bool(args.no_notify),
            interval_seconds=args.interval,
            max_cycles=args.max_cycles,
            ignore_sessions=bool(args.ignore_sessions),
        )

    if args.command == "monitor-funnel-replay":
        return _run_monitor_funnel_replay(
            positions_path=Path(args.positions),
            market=str(args.market),
            start=args.start,
            end=args.end,
            write_cost_log=args.write_cost_log,
            skip_announcements=bool(args.skip_announcements),
            live_llm=bool(args.live_llm),
        )

    if args.command == "report":
        synthetic = not bool(args.live)
        return _run_report(
            market=args.market,
            as_of=args.as_of,
            out_dir=args.out,
            shadow_dir=args.shadow_dir,
            synthetic=synthetic,
            universe=args.universe,
        )

    if args.command == "agent-eval":
        source = str(args.source)
        out = args.out
        if out is None:
            out = (
                Path("docs/agent-eval/agent-ic-llm.md")
                if source == "llm"
                else Path("docs/agent-eval/agent-ic.md")
            )
        return _run_agent_eval(
            shadow_dir=args.shadow_dir,
            prices=args.prices,
            out=out,
            source=source,
        )

    if args.command == "signal-corr":
        return _run_signal_corr(
            shadow_dir=args.shadow_dir,
            prices=args.prices,
            out=args.out,
            include_synthetic=bool(args.include_synthetic),
        )

    if args.command == "monthly-review":
        month = str(args.month)
        out = args.out if args.out is not None else Path("docs/reviews") / f"{month}.md"
        return _run_monthly_review(
            month=month,
            shadow_dir=args.shadow_dir,
            cost_log=args.cost_log,
            prices=args.prices,
            out=out,
            include_synthetic=bool(args.include_synthetic),
        )

    if args.command == "dashboard":
        return _run_dashboard(
            shadow_dir=args.shadow_dir,
            reports_dir=args.reports_dir,
            backtests_dir=args.backtests_dir,
            agent_eval=args.agent_eval,
            out=args.out,
        )

    if args.command == "schedule":
        # Default to live (A4). Pass --synthetic for demo-only report.
        return _run_schedule(
            once=args.once,
            as_of=args.as_of,
            out_dir=args.out,
            shadow_dir=args.shadow_dir,
            synthetic=bool(args.synthetic),
            universe=args.universe,
            skip_ingest=bool(args.skip_ingest),
            skip_seed=bool(args.skip_seed),
            skip_news=bool(getattr(args, "skip_news", False)),
        )

    if args.command == "ingest-daily":
        return _run_ingest_daily(
            universe=args.universe,
            as_of=args.as_of,
            source=args.source,
            lookback_sessions=args.lookback_sessions,
        )

    if args.command == "ingest":
        if args.from_archive is not None:
            dataset = args.dataset
            if dataset == "index":
                dataset = "price_daily"
            _replay_normalize(args.from_archive, load=args.load, dataset=dataset)
            return 0

        symbols: list[str] = []
        if args.universe:
            from quantagent.core.universe import load_universe_config

            cfg = load_universe_config(args.universe)
            symbols = list(cfg.bootstrap_symbols)
            print(f"ingest universe={cfg.code} symbols={len(symbols)}")
        elif args.symbols:
            symbols = [s.strip() for s in args.symbols.split(",") if s.strip()]

        if args.dataset == "trading_calendar":
            from datetime import timedelta

            end = args.end or (date.today() + timedelta(days=365))
            start = args.start
            if args.daily:
                start = end = date.today()
            asyncio.run(
                _ingest_calendar(
                    start=start,
                    end=end,
                    source=args.source,
                    archive_root=args.archive_root,
                    load=args.load,
                    dual_check=bool(args.dual_check),
                )
            )
            return 0

        if args.dataset == "security_industry":
            if args.source != "akshare":
                print(
                    "security_industry ingest currently supports --source akshare only",
                    file=sys.stderr,
                )
                return 2
            end = args.end or date.today()
            # symbols/universe optional: omit → full market L1 memberships
            if not symbols and not args.universe and not args.symbols:
                print("ingest industry: no symbol filter (full L1 memberships)")
            asyncio.run(
                _ingest_industry(
                    symbols=symbols or None,
                    end=end,
                    archive_root=args.archive_root,
                    load=args.load,
                )
            )
            return 0

        if args.dataset in {"news", "announcement"}:
            feed = args.news_feed or args.source
            if args.dataset == "announcement":
                feed = args.news_feed or "em_announce"
            if feed not in {"cls", "em", "em_announce"}:
                print(
                    "news/announcement requires --news-feed cls|em|em_announce "
                    "(or --source with those values)",
                    file=sys.stderr,
                )
                return 2
            end = args.end or date.today()
            if args.daily:
                end = date.today()
            asyncio.run(
                _ingest_news(
                    feed=feed,
                    target_date=end,
                    archive_root=args.archive_root,
                    load=args.load,
                )
            )
            return 0

        if not symbols:
            print(
                "ingest requires --symbols, --universe, or --from-archive",
                file=sys.stderr,
            )
            return 2

        if args.dataset == "financial_statement":
            end = args.end or date.today()
            asyncio.run(
                _ingest_financials(
                    symbols=symbols,
                    end=end,
                    archive_root=args.archive_root,
                    load=args.load,
                )
            )
            return 0

        if args.dataset == "adjust_factor":
            if args.daily:
                today = date.today()
                start = end = today
            elif args.start is None or args.end is None:
                print(
                    "adjust_factor ingest requires --start/--end or --daily",
                    file=sys.stderr,
                )
                return 2
            else:
                start, end = args.start, args.end
            asyncio.run(
                _ingest_adjust_factor(
                    symbols=symbols,
                    start=start,
                    end=end,
                    archive_root=args.archive_root,
                    load=args.load,
                )
            )
            return 0

        if args.dataset == "valuation_daily":
            if args.daily:
                today = date.today()
                start = end = today
            elif args.start is None or args.end is None:
                print(
                    "valuation_daily ingest requires --start/--end or --daily",
                    file=sys.stderr,
                )
                return 2
            else:
                start, end = args.start, args.end
            asyncio.run(
                _ingest_valuation(
                    symbols=symbols,
                    start=start,
                    end=end,
                    archive_root=args.archive_root,
                    load=args.load,
                )
            )
            return 0

        kind = "index" if args.dataset == "index" else "price"
        if args.daily:
            today = date.today()
            start = end = today
        elif kind == "index":
            start = args.start or date(2015, 1, 1)
            end = args.end or date.today()
        else:
            if args.start is None or args.end is None:
                print("ingest requires --start/--end or --daily", file=sys.stderr)
                return 2
            start, end = args.start, args.end

        asyncio.run(
            _ingest_prices(
                symbols=symbols,
                start=start,
                end=end,
                source=args.source,
                archive_root=args.archive_root,
                load=args.load,
                kind=kind,
                dual_check=bool(args.dual_check),
            )
        )
        return 0

    print(f"command '{args.command}' is not implemented yet (P0 later / P1)", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
