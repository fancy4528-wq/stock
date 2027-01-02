# 进度交接（2027-01-02）

新对话先读这份，再读 [phase-log](phase-log.md) 和 [12-roadmap](12-roadmap.md)。数字以仓库文档和本地 `data/shadow/` 日记为准。

## 现在在哪

| 项 | 状态 |
|---|---|
| 阶段 | **P4 / Gate 4 观察期**。P0–P3 已过 |
| Gate 3 结论 | L4 样本外未优于 L2，工作模型是 CSI300 五年窗 **L2 等权**（`gate3-l2-equal-v1`） |
| Fusion | 冻结为 **equal-v1**。相关矩阵上的「应合并」只记录，不改权重 |
| Shadow | 六组合日频观察到 **2026-12-31** |
| 观察时钟 | 以最晚上线的 `shadow_fused` / `shadow_fused_norisk` 为准，起点 **2026-10-27**。满 3 个自然月约在 **2027-01-27** 前后，此前不能关 Gate 4 |
| 今日 | 2027-01-02 休市。2027 交易日历已入库；live 调度已于当日 13:42 重启。下一开市日 **2027-01-04** |

Gate 4 关门清单见 [12-roadmap §3.5](12-roadmap.md) 与 [08-backtest-eval](08-backtest-eval.md)。工程项大多已齐；还卡在 Shadow 满 3 个月，以及 LLM 独立排序样本仍薄。

## 冻结决策

- Shadow 与 `shadow_agent` / fused **继续用启发式排序**，保证观察期净值不断档。启发式分数来自 20 日收益，因此 `shadow_factor` 与 `shadow_agent` 净值仍相同。
- 真 LLM 排序另记 `data/shadow/agent_scores_llm.jsonl`，不进影子组合。
- 不因启发式 Agent IC 为负、或 `factor`/`stock` 相关 +1.000，去改 Fusion 或反复调 prompt 刷 IC。
- 日记按 `as_of` 追加，不回写。
- 直接推 `main` 会被拦。合入走功能分支 → PR → merge。

## 刚完成、尚未在旧对话之外广为人知的事

1. **双日记（2026-12-20 起）**  
   live 日报仍跑 `use_llm=False` 写 `agent_scores.jsonl`。另跑 `use_llm=True`，成功时写 `agent_scores_llm.jsonl`。`make agent-eval-llm` 只读后者。

2. **LLM 日记曾是启发式副本（2026-12-21～12-28）**  
   StockAgent 把带综合分的 scaffold 交给模型，模型照抄。这 6 天已落盘，评估时忽略。

3. **独立打分（2026-12-28 落地，12-29 起生效）**  
   LLM 路径 scaffold 去掉 `score` / `confidence`，prompt 要求模型自己打分。若某日截面仍与启发式逐位相同，当天不写 LLM 日记。`agent-eval --source llm` 也会丢掉复制日。

4. **Reporter `statement`（同日落地）**  
   prompt 补上 `notable_observations.statement`；缺字段时用 `metric=value` 回填。12-29、12-30 的 Reporter LLM 已通过。

5. **2027 日历与调度（2027-01-01～01-02）**  
   `trading_calendar` 已覆盖 2027 全年，开市日到 2027-12-31。1 月 4 日开市，春节 2 月 5–13 日休市。`load_trading_calendar` 有进程内缓存，补日历后必须重启已挂着的 `schedule --live`。

6. **12 月自评与评估窗口（2027-01-02）**  
   已写 [reviews/2026-12.md](reviews/2026-12.md)。`agent-eval` / `signal-corr` 窗口更新到 12-31。

## 当前读数（截至 2026-12-31）

日报：`docs/daily-reports/2026-12-21.md` … `2026-12-31.md`（12-26、12-27 休市）。

Shadow 自启动累计 / 最大回撤：

| 组合 | 起点 | 交易日 | 累计 | 最大回撤 |
|---|---|---:|---:|---:|
| `shadow_baseline` | 2026-09-05 | 94 | +0.34% | −1.86% |
| `shadow_factor` | 2026-09-05 | 94 | +0.23% | −2.31% |
| `shadow_quant` | 2026-10-15 | 56 | +0.69% | −2.05% |
| `shadow_agent` | 2026-09-21 | 66 | +0.23% | −2.31% |
| `shadow_fused` | 2026-10-27 | 48 | +0.66% | −1.89% |
| `shadow_fused_norisk` | 2026-10-27 | 48 | +0.66% | −1.92% |

12 月月收益：baseline +0.40%，factor/agent −0.17%，quant +1.01%，fused +1.18%，fused_norisk +1.16%。详见 [reviews/2026-12.md](reviews/2026-12.md)。

正式评估窗口已到 12-31：

- 启发式 Agent 5 日 IC **−0.047**（t=−1.10，38 个截面），见 [agent-eval/agent-ic.md](agent-eval/agent-ic.md)
- `factor` vs `stock` Spearman **+1.000**（39 天），已标应合并，见 [reviews/signal-corr.md](reviews/signal-corr.md)
- 11 月自评见 [reviews/2026-11.md](reviews/2026-11.md)；12 月自评见 [reviews/2026-12.md](reviews/2026-12.md)

LLM 日记：

| 日期 | 与启发式对照 | 读法 |
|---|---|---|
| 12-21～12-28 | 15/15 相同 | 副本，不进 LLM IC |
| 12-29 | 15/15 不同 | 独立样本开始 |
| 12-30 | 15/15 不同 | 独立样本 |
| 12-31 | 14/15 不同 | 独立样本 |

独立三天的分数挤在 0.50 附近，confidence 多为 0.35。排序已经离开启发式，但截面区分度很弱。这三天的 5 日收益要到约 2027-01-06 才齐。先继续记账，满 20 个有效截面前不据此改权重，也不为拉开分数去改 prompt。

## 已知缺口

1. **Reporter 仍可能 schema_fail。** 12-31 失败原因是 `evidence.excerpt` 超过 400 字，已不是 `statement`。流水线会回退确定性摘要，日报和 Shadow 仍会写出。
2. **LLM 独立样本仍薄。** 目前只有 3 个交易日，5 日标签尚未齐。
3. **撮合校准属于 Gate 7b**，Gate 4 报告第 7 节继续标明未校准。
4. **本地日记不进 git。** `data/shadow/*.jsonl` 在 `.gitignore` 的 `/data/` 下。换机器或新环境时，观察期记录以这台机器的 `data/shadow/` 为准。
5. **补日历后要重启调度。** `load_trading_calendar` 缓存在进程内；只跑 `ingest-calendar` 不会刷新已挂着的 `schedule --live`。

## 下一步（按顺序）

1. 确认 `make schedule-live-hang` 仍挂着；补跑用 `make schedule-live`。二者分别对应 `schedule --live` 与 `schedule --once --live`。
2. 2027-01-04 18:00 看第一份 2027 日报：流水线是否跑通、Shadow 是否写到当天、LLM 日记是否仍独立。
3. 观察 Reporter 是否再因 excerpt 超长回退；若连续失败，再截断或改 prompt。
4. LLM IC 等独立样本靠近 20 个交易日再看 `make agent-eval-llm`。
5. Gate 4 观察期满（约 2027-01-27）后再做关门盘点。在那之前不改 Fusion 权重。

## 新对话怎么接

```text
工作目录: c:\fcy\program\stock
先读: docs/progress.md → docs/phase-log.md → docs/12-roadmap.md Gate 4
日报: docs/daily-reports/
评估: docs/agent-eval/  docs/reviews/  docs/backtest-reports/
日记: data/shadow/   （本地，不入库）
调度: make schedule-live-hang
```

常用命令：

| 目的 | 命令 |
|---|---|
| 补交易日历 | `make ingest-calendar` |
| 挂 live 调度 | `make schedule-live-hang` |
| 启发式 Agent IC | `make agent-eval PRICES=...` |
| LLM Agent IC | `make agent-eval-llm PRICES=...` |
| 信号相关 | `make signal-corr PRICES=...` |
| 月度自评 | `make monthly-review MONTH=2026-12 PRICES=...` |

评估价格面板可放到 `data/_eval_prices.parquet`（本地，不入库）。上次导出窗口是 2026-10-08 → 2026-12-31。

改代码后至少跑：

```text
uv run ruff format <changed files>
uv run ruff check <changed files>
uv run mypy <changed src files>
uv run pytest tests/unit/agents/test_research_llm.py tests/unit/agents/test_reporter.py tests/unit/reporting/test_llm_agent_journal.py tests/unit/evaluation/test_agent_eval.py -q
```

## 关键路径

| 路径 | 用途 |
|---|---|
| `src/quantagent/reporting/pipeline.py` | 日报 live 流水线、双日记、复制日拦截 |
| `src/quantagent/agents/stock/agent.py` | StockAgent；LLM scaffold 不含综合分 |
| `src/quantagent/agents/reporter/agent.py` | Reporter；缺 `statement` 时回填 |
| `prompts/stock/v1.md` / `prompts/reporter/v1.md` | 上述两条 prompt |
| `data/shadow/agent_scores.jsonl` | 启发式 Agent 日记 |
| `data/shadow/agent_scores_llm.jsonl` | LLM Agent 日记 |
| `docs/cost-log.md` / `docs/reporter-validation-log.md` | 费用与 Reporter 校验 |
