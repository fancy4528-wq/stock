"""Unit tests for ReporterAgent and Evidence validation."""

from __future__ import annotations

import json
from datetime import date

import pytest

from quantagent.agents.base import AgentContext
from quantagent.agents.llm.client import EchoLLMClient
from quantagent.agents.llm.prompts import load_prompt
from quantagent.agents.reporter import ReporterAgent, build_deterministic_report
from quantagent.agents.reporter.agent import _parse_llm_daily_report
from quantagent.agents.validation import require_evidence
from quantagent.reporting.pipeline import build_synthetic_bundle
from quantagent.shared.errors import EvidenceMissingError


def test_deterministic_report_has_evidence() -> None:
    bundle = build_synthetic_bundle(date(2026, 9, 1))
    report = build_deterministic_report(bundle)
    assert len(report.evidence) >= 3
    assert "数据显示" in report.market_summary
    assert "买入" not in report.market_summary
    require_evidence(report.evidence, min_count=3)


@pytest.mark.asyncio
async def test_reporter_agent_null_llm() -> None:
    bundle = build_synthetic_bundle(date(2026, 9, 1))
    agent = ReporterAgent()
    ctx = AgentContext(as_of=bundle.as_of, market="CN", run_id=bundle.run_id)
    report = await agent.run(ctx, bundle)
    assert report.run_id == bundle.run_id
    assert report.as_of == bundle.as_of


@pytest.mark.asyncio
async def test_reporter_agent_echo_llm_invalid_falls_back() -> None:
    """Partial / non-schema JSON must not kill the scheduled daily pipeline."""
    bundle = build_synthetic_bundle(date(2026, 9, 1))
    agent = ReporterAgent(llm=EchoLLMClient('{"market_summary": "x"}'))
    ctx = AgentContext(as_of=bundle.as_of, market="CN", run_id=bundle.run_id)
    report = await agent.run(ctx, bundle)
    assert report.run_id == bundle.run_id
    assert any(d.action == "schema_fail" for d in agent.degradations)


@pytest.mark.asyncio
async def test_reporter_agent_echo_llm_prose_falls_back() -> None:
    """Prose (Expecting value at char 0) must degrade to deterministic."""
    bundle = build_synthetic_bundle(date(2026, 9, 1))
    agent = ReporterAgent(llm=EchoLLMClient("今日市场震荡，详见上文。"))
    ctx = AgentContext(as_of=bundle.as_of, market="CN", run_id=bundle.run_id)
    report = await agent.run(ctx, bundle)
    assert "数据显示" in report.market_summary
    assert any("JSON" in d.impact or "解析" in d.impact for d in agent.degradations)


def test_require_evidence_raises() -> None:
    with pytest.raises(EvidenceMissingError):
        require_evidence([], min_count=1)


def test_reporter_prompt_requires_observation_statement() -> None:
    prompt = load_prompt("reporter")
    assert "statement" in prompt
    assert "metric" in prompt


def test_parse_llm_report_fills_missing_observation_statement() -> None:
    bundle = build_synthetic_bundle(date(2026, 9, 1))
    payload = build_deterministic_report(bundle).model_dump(mode="json")
    for item in payload["notable_observations"]:
        item.pop("statement", None)
    report = _parse_llm_daily_report(json.dumps(payload, ensure_ascii=False), bundle)
    assert report.notable_observations
    assert all(obs.statement for obs in report.notable_observations)
    assert report.notable_observations[0].statement.startswith(
        report.notable_observations[0].metric
    )


@pytest.mark.asyncio
async def test_reporter_echo_llm_missing_statement_is_accepted() -> None:
    bundle = build_synthetic_bundle(date(2026, 9, 1))
    payload = build_deterministic_report(bundle).model_dump(mode="json")
    for item in payload["notable_observations"]:
        item.pop("statement", None)
    agent = ReporterAgent(llm=EchoLLMClient(json.dumps(payload, ensure_ascii=False)))
    ctx = AgentContext(as_of=bundle.as_of, market="CN", run_id=bundle.run_id)
    report = await agent.run(ctx, bundle)
    assert report.notable_observations
    assert all(obs.statement for obs in report.notable_observations)
    assert not any(d.action == "schema_fail" for d in agent.degradations)
