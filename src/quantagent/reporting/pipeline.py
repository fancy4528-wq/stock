"""Synthetic + live ReportBundle pipelines for daily reports."""

from __future__ import annotations

import logging
from dataclasses import replace
from datetime import date, timedelta
from pathlib import Path
from typing import Literal

from quantagent.agents.base import AgentContext
from quantagent.agents.llm.factory import build_llm_client, build_token_budget
from quantagent.agents.llm.metering import CostTracker
from quantagent.agents.reporter import ReporterAgent
from quantagent.agents.reporter.validation_log import ValidationTracker
from quantagent.agents.tools.market import (
    FactorRankRow,
    FactorRow,
    MarketOverview,
    QualityCheck,
    ReportBundle,
    RiskNote,
    SectorRow,
    ShadowStatusRow,
)
from quantagent.core.repository.pit import PITRepository
from quantagent.evaluation.agent import (
    JOURNAL_NAME,
    LLM_JOURNAL_NAME,
    AgentScoreDay,
    AgentScorePoint,
    append_agent_score_day,
    points_from_brief,
    points_from_score_map,
)
from quantagent.evaluation.decisions import (
    DecisionContextDay,
    append_decision_context_day,
    context_from_research,
    synthetic_context,
)
from quantagent.evaluation.shadow import ShadowConfig, ShadowEngine, scores_from_brief
from quantagent.evaluation.shadow.quant_signals import load_l2_equal_scores
from quantagent.evaluation.shadow.stats import summarize_unfilled
from quantagent.evaluation.shadow.types import ShadowDayRecord
from quantagent.evaluation.signals import SignalScoreDay, append_signal_score_day
from quantagent.execution.broker.simulated import PriceBar
from quantagent.reporting.daily import write_daily_report
from quantagent.reporting.live import finalize_live_bundle, load_live_report_data

logger = logging.getLogger(__name__)


def make_run_id(as_of: date, market: str = "CN") -> str:
    return f"{as_of.strftime('%Y%m%d')}-{market.lower()}-daily"


def synthetic_universe(n: int = 50) -> list[str]:
    return [f"{600000 + i}.SH" for i in range(n)]


def build_synthetic_bars(symbols: list[str], as_of: date, *, seed: int = 7) -> list[PriceBar]:
    bars: list[PriceBar] = []
    for i, sym in enumerate(symbols):
        # Deterministic pseudo-prices
        px = 10.0 + ((i * 17 + seed * 3) % 90)
        ret = ((i * 13 + seed) % 21 - 10) / 1000.0
        open_px = px
        close = px * (1.0 + ret)
        high = max(open_px, close) * 1.01
        low = min(open_px, close) * 0.99
        # Keep day amount above CN risk liquidity floor (50M) so shadow_fused
        # is not wiped in synthetic runs; limit-up still exercises risk A/B.
        vol = 5_000_000.0 + i * 10_000
        amount = max(vol * close, 60_000_000.0)
        bars.append(
            PriceBar(
                symbol=sym,
                trade_date=as_of,
                open=open_px,
                high=high,
                low=low,
                close=close,
                volume=vol,
                amount=amount,
                is_limit_up=(i == 3),  # one limit-up name for unfilled demo
            )
        )
    return bars


def build_synthetic_bundle(
    as_of: date,
    *,
    run_id: str | None = None,
    market: str = "CN",
    shadow_rows: list[ShadowStatusRow] | None = None,
    risk_notes: list[RiskNote] | None = None,
) -> ReportBundle:
    run_id = run_id or make_run_id(as_of, market)
    symbols = synthetic_universe(50)
    industries = ["电子", "食品饮料", "银行", "医药生物", "电力设备"]
    sectors = [
        SectorRow(
            industry=ind,
            n_names=10,
            ret_1d=0.01 - i * 0.004,
            ret_5d=0.02 - i * 0.008,
            ret_20d=0.05 - i * 0.02,
        )
        for i, ind in enumerate(industries)
    ]
    factors = [
        FactorRow(factor="mom_20d", long_short_1d=0.0031, ic_mean_20d=0.042),
        FactorRow(factor="mom_60d", long_short_1d=0.0024, ic_mean_20d=0.038),
        FactorRow(factor="rev_5d", long_short_1d=-0.0018, ic_mean_20d=-0.028),
        FactorRow(factor="vol_20d", long_short_1d=-0.0011, ic_mean_20d=-0.019),
        FactorRow(factor="turnover_20d", long_short_1d=0.0022, ic_mean_20d=0.035),
        FactorRow(factor="turnover_ratio_5_60", long_short_1d=0.0015, ic_mean_20d=0.021),
        FactorRow(factor="ep_ttm", long_short_1d=0.0009, ic_mean_20d=0.015),
        FactorRow(factor="amihud_illiq_20d", long_short_1d=-0.0007, ic_mean_20d=-0.012),
    ]
    ranks = [
        FactorRankRow(
            rank=i + 1,
            symbol=symbols[i],
            name=f"Demo{i}",
            score_pctile=0.98 - i * 0.02,
            ret_20d=0.18 - i * 0.03,
        )
        for i in range(5)
    ]
    return ReportBundle(
        as_of=as_of,
        run_id=run_id,
        market=market,
        market_overview=MarketOverview(
            as_of=as_of,
            index_close=3842.15,
            index_return_1d=0.0062,
            n_up=32,
            n_down=18,
            total_amount=4.86e10,
            amount_vs_20d=0.12,
            avg_turnover=0.0182,
            up_down_pctile_20d=0.68,
            amount_pctile_20d=0.74,
            turnover_pctile_20d=0.61,
        ),
        sectors=sectors,
        factors=factors,
        factor_ranks=ranks,
        factor_rank_name="mom_20d",
        shadow=shadow_rows or [],
        risk_notes=risk_notes
        or [
            RiskNote(text="当前回撤在阈值内（阈值 -15%）"),
        ],
        quality=[
            QualityCheck(name="行情完整性", ok=True, detail="50/50"),
            QualityCheck(name="双源校验", ok=True, detail="最大差异 0.02%"),
            QualityCheck(name="财务数据", ok=True, detail="无新增"),
            QualityCheck(name="PIT 校验", ok=True),
            QualityCheck(name="未来函数哨兵", ok=True),
        ],
        data_sources=[
            "行情：synthetic demo（无外部源）",
            "因子：synthetic 8 MVP factors (mom/rev/vol/turnover/ep/illiq)",
        ],
        code_version="dev",
    )


def _reject_stats(shadow_recs: list[ShadowDayRecord]) -> dict[str, int]:
    return summarize_unfilled(shadow_recs)


def _shadow_notes(shadow_recs: list[ShadowDayRecord]) -> list[RiskNote]:
    seen_unfilled: set[str] = set()
    unfilled_notes: list[RiskNote] = []
    for r in shadow_recs:
        for u in r.unfilled:
            key = f"{u['symbol']}:{u['reason']}"
            if key in seen_unfilled:
                continue
            seen_unfilled.add(key)
            unfilled_notes.append(RiskNote(text=f"未执行项：{u['symbol']} {u['reason']}"))
    return unfilled_notes


def _shadow_rows_from_recs(shadow_recs: list[ShadowDayRecord]) -> list[ShadowStatusRow]:
    return [
        ShadowStatusRow(
            portfolio=r.portfolio,
            ret_1d=r.ret_1d,
            ret_cum=r.ret_cum,
            max_drawdown=r.max_drawdown,
            n_positions=r.n_positions,
        )
        for r in shadow_recs
    ]


def _synthetic_agent_scores(symbols: list[str]) -> dict[str, float]:
    """Deterministic Agent-like ranking distinct from mom_20d factor order."""
    # Reverse-ish: mid-cap first so Top-N ≠ factor Top-N.
    n = len(symbols)
    return {sym: float((i * 7 + 3) % max(n, 1)) / max(n, 1) for i, sym in enumerate(symbols)}


def _synthetic_agent_points(symbols: list[str]) -> list[AgentScorePoint]:
    """Raw score plus a confidence spread, for the forward IC journal.

    Shadow still uses ``_synthetic_agent_scores`` alone. Confidence is stored
    beside the score so calibration is not baked into the ranking.
    """
    scores = _synthetic_agent_scores(symbols)
    buckets = (0.4, 0.6, 0.75, 0.9)
    confidences = {sym: buckets[i % 4] for i, sym in enumerate(symbols)}
    return points_from_score_map(scores, confidences)


def _synthetic_quant_scores(symbols: list[str]) -> dict[str, float]:
    """Deterministic L2-like ranking distinct from factor and agent Top-N."""
    n = len(symbols)
    return {sym: float((i * 11 + 5) % max(n, 1)) / max(n, 1) for i, sym in enumerate(symbols)}


def _live_quant_scores(
    *,
    as_of: date,
    universe_code: str,
    repo: PITRepository,
) -> tuple[dict[str, float], list[str]]:
    """Soft-compute L2 equal-weight scores for ``shadow_quant``."""
    try:
        scores = load_l2_equal_scores(as_of=as_of, universe=universe_code, repo=repo)
        if not scores:
            return {}, ["shadow_quant: empty l2 scores"]
        return scores, []
    except Exception as exc:  # noqa: BLE001 — soft-fail into degraded notes
        logger.warning("shadow_quant L2 scores failed: %s", exc)
        return {}, [f"shadow_quant: failed ({type(exc).__name__}: {exc})"]


async def _live_agent_scores(
    *,
    as_of: date,
    market: str,
    universe_code: str,
    repo: PITRepository,
    run_research: bool,
    run_id: str,
) -> tuple[dict[str, float], list[AgentScorePoint], list[str], DecisionContextDay | None]:
    """Soft-run research DAG (heuristic, no RAG) for shadow_agent scores.

    The score map keeps the small confidence tie-break used by shadow.
    Points keep raw score and confidence for the IC journal. When the brief
    is present, day-level regime / volatility tags are returned for the
    decision-context journal.
    """
    if not run_research:
        return {}, [], ["shadow_agent: research skipped"], None
    try:
        from quantagent.agents.orchestrator import run_research_live

        result, facts = await run_research_live(
            as_of=as_of,
            market=market,
            universe=universe_code,
            max_stocks=15,
            max_industries=5,
            include_knowledge=False,
            use_llm=False,
            repo=repo,
        )
        points = points_from_brief(result.brief)
        scores = scores_from_brief(result.brief)
        notes: list[str] = []
        if result.aborted:
            notes.append(f"shadow_agent: research aborted ({result.abort_reason})")
        if not scores:
            notes.append("shadow_agent: empty stock_ranking")
        context: DecisionContextDay | None = None
        if result.brief is not None:
            context = context_from_research(
                as_of=as_of,
                run_id=run_id,
                brief=result.brief,
                facts=facts,
                origin="live",
            )
        else:
            notes.append("decision_context: no brief; tags skipped")
        return scores, points, notes, context
    except Exception as exc:  # noqa: BLE001 — soft-fail into degraded notes
        logger.warning("shadow_agent research failed: %s", exc)
        return {}, [], [f"shadow_agent: research failed ({type(exc).__name__}: {exc})"], None


def llm_stock_ranking_ready(
    *,
    llm_enabled: bool,
    stock_llm_calls: int,
    stock_schema_fails: int,
    n_points: int,
) -> bool:
    """True when the ranking came from at least one successful StockAgent LLM call.

    A Null client, a day with no stock calls, or a day where every ranked name
    fell back to the heuristic must not enter the LLM journal.
    """
    if not llm_enabled or stock_llm_calls <= 0 or n_points <= 0:
        return False
    return stock_schema_fails < n_points


def llm_ranking_copied_heuristic(
    llm_points: list[AgentScorePoint],
    heuristic_points: list[AgentScorePoint],
    *,
    abs_tol: float = 1e-9,
) -> bool:
    """True when every overlapping name still carries the heuristic score."""
    heuristic = {point.symbol: point for point in heuristic_points}
    compared = 0
    for point in llm_points:
        base = heuristic.get(point.symbol)
        if base is None:
            continue
        compared += 1
        score_gap = abs(point.score - base.score)
        conf_gap = abs(point.confidence - base.confidence)
        if score_gap > abs_tol or conf_gap > abs_tol:
            return False
    return compared > 0


async def _live_llm_agent_points(
    *,
    as_of: date,
    market: str,
    universe_code: str,
    repo: PITRepository,
    run_research: bool,
) -> tuple[list[AgentScorePoint], list[str]]:
    """Soft-run the research DAG with the LLM and return raw stock scores.

    Shadow portfolios keep the heuristic ranking so their journals stay one
    signal. This path only feeds ``agent_scores_llm.jsonl``.
    """
    if not run_research:
        return [], ["shadow_agent_llm: research skipped"]
    try:
        from quantagent.agents.llm.client import NullLLMClient
        from quantagent.agents.orchestrator import run_research_live

        client = build_llm_client()
        if isinstance(client, NullLLMClient):
            return [], ["shadow_agent_llm: LLM_API_KEY missing; journal skipped"]
        result, _facts = await run_research_live(
            as_of=as_of,
            market=market,
            universe=universe_code,
            max_stocks=15,
            max_industries=5,
            include_knowledge=False,
            use_llm=True,
            repo=repo,
        )
        points = points_from_brief(result.brief)
        stock_calls = sum(
            1 for row in result.cost_records if row.agent == "stock" and row.mode == "llm"
        )
        stock_fails = sum(1 for note in result.degradations if note.impact.startswith("stock:"))
        notes: list[str] = []
        if result.aborted:
            notes.append(f"shadow_agent_llm: research aborted ({result.abort_reason})")
        if not llm_stock_ranking_ready(
            llm_enabled=result.llm_enabled,
            stock_llm_calls=stock_calls,
            stock_schema_fails=stock_fails,
            n_points=len(points),
        ):
            notes.append("shadow_agent_llm: ranking not from LLM; journal skipped")
            return [], notes
        return points, notes
    except Exception as exc:  # noqa: BLE001 — soft-fail into degraded notes
        logger.warning("shadow_agent LLM research failed: %s", exc)
        return [], [f"shadow_agent_llm: research failed ({type(exc).__name__}: {exc})"]


def _record_agent_scores(
    shadow_dir: Path | str,
    *,
    as_of: date,
    run_id: str,
    points: list[AgentScorePoint],
    origin: Literal["live", "synthetic"],
    source: Literal["heuristic", "llm"] | None = None,
    journal_name: str | None = None,
) -> None:
    wrote = append_agent_score_day(
        shadow_dir,
        AgentScoreDay(
            as_of=as_of,
            run_id=run_id,
            points=points,
            code_version="dev",
            origin=origin,
            source=source,
        ),
        journal_name=journal_name or JOURNAL_NAME,
    )
    if wrote:
        logger.info(
            "agent scores recorded as_of=%s n=%d journal=%s",
            as_of,
            len(points),
            journal_name or JOURNAL_NAME,
        )


def _record_signal_scores(
    shadow_dir: Path | str,
    *,
    as_of: date,
    run_id: str,
    factor_scores: dict[str, float],
    quant_scores: dict[str, float],
    agent_scores: dict[str, float],
    origin: Literal["live", "synthetic"],
) -> None:
    """Store the cross-sections Fusion and the shadows just consumed.

    ``stock`` is the Agent map. ``factor`` is shadow_factor only and is not a
    Fusion slot. Empty maps are omitted. A date already in the journal is kept.
    """
    signals: dict[str, dict[str, float]] = {}
    if factor_scores:
        signals["factor"] = factor_scores
    if quant_scores:
        signals["quant"] = quant_scores
    if agent_scores:
        signals["stock"] = agent_scores
    wrote = append_signal_score_day(
        shadow_dir,
        SignalScoreDay(
            as_of=as_of,
            run_id=run_id,
            origin=origin,
            code_version="dev",
            signals=signals,
        ),
    )
    if wrote:
        logger.info("signal scores recorded as_of=%s signals=%s", as_of, sorted(signals))


def _record_decision_context(
    shadow_dir: Path | str,
    day: DecisionContextDay | None,
) -> None:
    """Persist day-level regime / volatility / event tags for monthly §5."""
    if day is None:
        return
    wrote = append_decision_context_day(shadow_dir, day)
    if wrote:
        logger.info(
            "decision context recorded as_of=%s regime=%s vol=%s events=%s",
            day.as_of,
            day.market_regime,
            day.volatility,
            day.event_tags,
        )


async def run_daily_pipeline(
    *,
    as_of: date | None = None,
    market: str = "CN",
    out_dir: Path | str = Path("docs/daily-reports"),
    shadow_dir: Path | str = Path("data/shadow"),
    synthetic: bool = True,
    write_cost_log: bool = True,
    universe_code: str = "mvp_cn_50",
    repo: PITRepository | None = None,
    run_id: str | None = None,
    degraded: list[str] | None = None,
    run_research: bool = True,
) -> Path:
    """Shadow step -> ReporterAgent -> markdown (synthetic or live PIT).

    LLM: ``build_llm_client()`` uses NullLLMClient unless ``LLM_API_KEY`` is set.
    Budget: ADR-0010 ``daily_research`` pool via ``TokenBudget`` (pre-call reserve).

    Live path soft-runs L2 equal-weight scores for ``shadow_quant`` and the
    research DAG (heuristic, ``use_llm=False``) for ``shadow_agent`` Top-N;
    ``shadow_fused`` / ``shadow_fused_norisk`` fuse quant+agent inside
    ``ShadowEngine`` (norisk skips RiskEngine). Failures become degraded
    notes, not hard stops.

    Each run appends that day's heuristic Agent score and confidence to
    ``shadow_dir/agent_scores.jsonl``. A separate LLM research pass appends
    raw StockAgent scores to ``shadow_dir/agent_scores_llm.jsonl`` when the
    ranking actually came from the model. Shadow portfolios keep the
    heuristic ranking. The factor / quant / stock cross-sections passed to
    the shadows go to ``shadow_dir/signal_scores.jsonl``, and day-level
    ``market_regime`` / volatility / event tags go to
    ``shadow_dir/decision_context.jsonl`` (one row per ``as_of``). Forward
    IC, signal correlation, and condition accuracy are separate passes once
    returns exist. After the markdown is written, the static dashboard next
    to ``out_dir`` is rebuilt.
    """
    costs = CostTracker()
    validations = ValidationTracker()
    budget = build_token_budget(day=as_of)
    agent = ReporterAgent(
        llm=build_llm_client(),
        cost_tracker=costs,
        validation_tracker=validations,
        budget=budget,
        allocation="daily_research",
    )

    if synthetic:
        as_of = as_of or (date.today() - timedelta(days=1))
        run_id = make_run_id(as_of, market)
        symbols = synthetic_universe(50)
        bars = build_synthetic_bars(symbols, as_of)
        scores = {sym: 1.0 - i * 0.01 for i, sym in enumerate(symbols)}
        quant_scores = _synthetic_quant_scores(symbols)
        agent_scores = _synthetic_agent_scores(symbols)
        _record_agent_scores(
            shadow_dir,
            as_of=as_of,
            run_id=run_id,
            points=_synthetic_agent_points(symbols),
            origin="synthetic",
        )
        _record_signal_scores(
            shadow_dir,
            as_of=as_of,
            run_id=run_id,
            factor_scores=scores,
            quant_scores=quant_scores,
            agent_scores=agent_scores,
            origin="synthetic",
        )
        _record_decision_context(
            shadow_dir,
            synthetic_context(as_of=as_of, run_id=run_id),
        )
        engine = ShadowEngine(
            shadow_dir,
            cfg=ShadowConfig(
                baseline_n=50,
                factor_top_n=15,
                quant_top_n=15,
                agent_top_n=15,
                fused_top_n=15,
            ),
            code_version="dev",
        )
        engine.load_history_metrics()
        shadow_recs = await engine.step(
            as_of=as_of,
            run_id=run_id,
            bars=bars,
            baseline_symbols=symbols,
            factor_scores=scores,
            quant_scores=quant_scores,
            agent_scores=agent_scores,
        )
        reject_stats = _reject_stats(shadow_recs)
        bundle = build_synthetic_bundle(
            as_of,
            run_id=run_id,
            market=market,
            shadow_rows=_shadow_rows_from_recs(shadow_recs),
            risk_notes=_shadow_notes(shadow_recs)
            or [RiskNote(text="当前回撤在阈值内（阈值 -15%）")],
        ).model_copy(update={"reject_stats": reject_stats})
        ctx = AgentContext(as_of=as_of, market=market, run_id=run_id, code_version="dev")
    else:
        pit = repo or PITRepository()
        provisional = as_of or (date.today() - timedelta(days=1))
        provisional_run_id = run_id or make_run_id(provisional, market)
        live = load_live_report_data(
            pit,
            as_of=provisional,
            run_id=provisional_run_id,
            market=market,
            universe_code=universe_code,
            degraded=degraded,
        )
        as_of = live.as_of
        run_id = run_id or make_run_id(as_of, market)
        live = replace(
            live,
            run_id=run_id,
            bundle_partial=live.bundle_partial.model_copy(
                update={"as_of": as_of, "run_id": run_id}
            ),
        )
        quant_scores, quant_notes = _live_quant_scores(
            as_of=as_of,
            universe_code=universe_code,
            repo=pit,
        )
        agent_scores, agent_points, agent_notes, decision_ctx = await _live_agent_scores(
            as_of=as_of,
            market=market,
            universe_code=universe_code,
            repo=pit,
            run_research=run_research,
            run_id=run_id,
        )
        _record_agent_scores(
            shadow_dir,
            as_of=as_of,
            run_id=run_id,
            points=agent_points,
            origin="live",
            source="heuristic",
        )
        llm_points, llm_notes = await _live_llm_agent_points(
            as_of=as_of,
            market=market,
            universe_code=universe_code,
            repo=pit,
            run_research=run_research,
        )
        if llm_points and llm_ranking_copied_heuristic(llm_points, agent_points):
            llm_notes = [
                *llm_notes,
                "shadow_agent_llm: scores copied heuristic; journal skipped",
            ]
            llm_points = []
        _record_agent_scores(
            shadow_dir,
            as_of=as_of,
            run_id=run_id,
            points=llm_points,
            origin="live",
            source="llm",
            journal_name=LLM_JOURNAL_NAME,
        )
        agent_notes = [*agent_notes, *llm_notes]
        _record_signal_scores(
            shadow_dir,
            as_of=as_of,
            run_id=run_id,
            factor_scores=live.factor_scores,
            quant_scores=quant_scores,
            agent_scores=agent_scores,
            origin="live",
        )
        _record_decision_context(shadow_dir, decision_ctx)
        n = len(live.symbols)
        n_scored = len(live.factor_scores)
        n_quant = len(quant_scores)
        n_agent = len(agent_scores)
        engine = ShadowEngine(
            shadow_dir,
            cfg=ShadowConfig(
                baseline_n=max(n, 1),
                factor_top_n=min(15, max(n_scored, 1)),
                quant_top_n=min(15, max(n_quant, 1)) if n_quant else 15,
                agent_top_n=min(15, max(n_agent, 1)) if n_agent else 15,
                fused_top_n=min(15, max(max(n_quant, n_agent), 1)),
            ),
            code_version="dev",
        )
        engine.load_history_metrics()
        shadow_recs = await engine.step(
            as_of=as_of,
            run_id=run_id,
            bars=live.bars,
            baseline_symbols=live.symbols,
            factor_scores=live.factor_scores,
            quant_scores=quant_scores,
            agent_scores=agent_scores,
        )
        reject_stats = _reject_stats(shadow_recs)
        risk = (
            _shadow_notes(shadow_recs)
            + [RiskNote(text=n) for n in quant_notes]
            + [RiskNote(text=n) for n in agent_notes]
        )
        bundle = finalize_live_bundle(
            live,
            shadow_rows=_shadow_rows_from_recs(shadow_recs),
            risk_notes=risk,
        ).model_copy(update={"reject_stats": reject_stats})
        ctx = AgentContext(as_of=as_of, market=market, run_id=run_id, code_version="dev")

    report = await agent.run(ctx, bundle)
    if agent.degradations:
        extra = [
            RiskNote(text=f"预算降级[{d.allocation}/{d.action}]: {d.impact}")
            for d in agent.degradations
        ]
        bundle = bundle.model_copy(update={"risk_notes": list(bundle.risk_notes) + extra})
    out = Path(out_dir) / f"{as_of.isoformat()}.md"
    write_daily_report(report, bundle, out)
    if write_cost_log:
        costs.append_cost_log(Path("docs/cost-log.md"))
        validations.append_validation_log(Path("docs/reporter-validation-log.md"))
    from quantagent.reporting.dashboard import refresh_readout

    refresh_readout(reports_dir=Path(out_dir), shadow_dir=Path(shadow_dir))
    return out
