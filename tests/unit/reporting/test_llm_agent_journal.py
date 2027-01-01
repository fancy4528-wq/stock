"""LLM stock rankings are recorded apart from the heuristic shadow journal."""

from __future__ import annotations

from quantagent.evaluation.agent.types import AgentScorePoint
from quantagent.reporting.pipeline import (
    llm_ranking_copied_heuristic,
    llm_stock_ranking_ready,
)


def test_llm_ranking_requires_a_successful_stock_call() -> None:
    assert (
        llm_stock_ranking_ready(
            llm_enabled=True,
            stock_llm_calls=15,
            stock_schema_fails=2,
            n_points=15,
        )
        is True
    )


def test_heuristic_fallback_is_not_an_llm_ranking() -> None:
    assert (
        llm_stock_ranking_ready(
            llm_enabled=False,
            stock_llm_calls=0,
            stock_schema_fails=0,
            n_points=15,
        )
        is False
    )
    assert (
        llm_stock_ranking_ready(
            llm_enabled=True,
            stock_llm_calls=15,
            stock_schema_fails=15,
            n_points=15,
        )
        is False
    )
    assert (
        llm_stock_ranking_ready(
            llm_enabled=True,
            stock_llm_calls=0,
            stock_schema_fails=0,
            n_points=15,
        )
        is False
    )


def test_copied_heuristic_scores_are_not_an_independent_llm_ranking() -> None:
    heuristic = [
        AgentScorePoint(symbol="000001.SZ", score=0.812345678901234, confidence=0.55),
        AgentScorePoint(symbol="000002.SZ", score=0.412345678901234, confidence=0.44),
    ]
    copied = [
        AgentScorePoint(symbol="000001.SZ", score=0.812345678901234, confidence=0.55),
        AgentScorePoint(symbol="000002.SZ", score=0.412345678901234, confidence=0.44),
    ]
    independent = [
        AgentScorePoint(symbol="000001.SZ", score=0.41, confidence=0.62),
        AgentScorePoint(symbol="000002.SZ", score=0.73, confidence=0.58),
    ]
    rounded = [
        AgentScorePoint(
            symbol="000001.SZ",
            score=0.812345678901234,
            confidence=0.5500000000004,
        ),
        AgentScorePoint(symbol="000002.SZ", score=0.412345678901234, confidence=0.44),
    ]
    assert llm_ranking_copied_heuristic(copied, heuristic) is True
    assert llm_ranking_copied_heuristic(independent, heuristic) is False
    assert llm_ranking_copied_heuristic(rounded, heuristic) is True
