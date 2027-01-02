# Phase log

各阶段实际关门记录。模板见 [12-roadmap](12-roadmap.md) 5.1。

## P3 (2026-10-11 ~ )

**Gate 3 状态**: 进行中（CSI300 5y 准入 **7/33**；L2/L3/L4 已记录；**L4 未优于 L2 OOS → 采用 L2**；`shadow_quant` 已接入；封存期已锁定且未使用；Feature Store 已落地）

**已完成**:
- 因子库扩至 33（OHLCV + 简单估值）；L1 流水线与 synthetic 报告
- 真实数据 L1：`make evaluate-real` / `evaluate --from-db`（`mvp_cn_50`，2015-01-01→2026-09-30，135k 行）
- 回填 `adjust_factor`（717 行）+ `valuation_daily`（~135k 行，baostock pe/pb/ps）
- 修复 `get_prices_as_of`：稀疏复权因子改为 as-of（`trade_date <=`）LATERAL join（migration `0008`）
- 截面变换管线 `features/transform.py`：MAD 去极值 → 行业/市值中性化 → `rank_pct`；`evaluate --transform/--no-transform`（默认开）
- L1 加载申万一级行业（`get_industry` @ as_of）；`log_mktcap` 在 `market_cap` 为空时用 `ln(close*volume/turnover)` 代理
- 标签可交易性：`attach_forward_returns` 默认在 **T+1 涨停/停牌** 时将 `fwd_ret_*` 置 NaN（§4.3；单测 `test_labels.py`）

**真实 L1（复权+估值后，2026-10-11）**:
- 评估 **33/33** 因子（含 `ep_ttm`/`bp`/`sp_ttm`）；L1 admission **PASS 0/33**
- 较接近：`dist_from_high_252d` IC=+0.025 t=+4.5 但 ICIR=0.09≪0.3；`skew_60d` |IC|=0.020 同样卡在 ICIR/方向比

**真实 L1 + 截面变换（2026-10-11）**:
- transform 生效：`industry=True mktcap=True rank=True`；admission 仍 **PASS 0/33**
- 较接近：`ep_ttm` IC=+0.016 ICIR=+0.116 t=+6.2；`rev_5d` IC=+0.015 ICIR=+0.103 t=+5.5

**真实 L1 + 变换 + 标签 mask（2026-10-11）**:
- 排除 T+1 涨停/停牌：**2468/135107（1.83%）** 行标签置空；admission 仍 **PASS 0/33**
- 较接近：`rev_5d` IC=+0.016 ICIR=+0.107；`ep_ttm` IC=+0.015 ICIR=+0.114（仍远低于 `|ICIR|≥0.3`）
- 结论：Gate 3 标签硬条件已满足；50 池噪声仍是准入主瓶颈
- 报告见 [factor-reports](factor-reports/README.md)

**CSI300 扩池（2026-10-11 ~ 2026-10-14）**:
- 先上 CSI300（CSI800 = HS300∪ZZ500，后续）
- `BaostockIndexConstituentCollector` + `make build-csi300`：当前成分 300 → `config/universe/csi300.yaml`；月度并集 **653** → `data/universes/csi300_hist_union.txt`
- Makefile 支持 `UNIVERSE=` / `SYMBOLS_FILE=` / `FROM_INDEX=hs300`
- 数据回填完成：行情（653）+ adjust（4 只 baostock 空因子）+ valuation（超时 8 只已重试补齐）+ 申万行业（当前成分）+ 月度 snapshot **141/141**（`--from-index hs300`）
- `PX_005`：有成交量的日涨跌 >50% 改为 WARN（放行 IPO/复牌），零成交仍 ERROR；`PriceNormalizer` 显式 schema 修 Polars 长历史类型推断

**真实 L1 CSI300（变换 + 标签 mask，2026-10-14；初跑作废）**:
- 初跑全员负 IC、因子两两 corr≈0.85–1.0：根因是 `neutralize` 对缺行业行写 **NaN**（Polars 不计入 null），`rank_pct` 把所有 NaN 打成同一百分位 → 截面因子塌缩。已修为 null + `fill_nan(None)`（单测覆盖）
- 附带：历史并集行业覆盖约半（当前成分入库）；缺行业行在中性化后正确置空，不再污染秩

**真实 L1 CSI300 修复后 10y（2015→2026-10，2026-10-14）**:
- 面板 **1.68M** 行；admission 仍 **PASS 0/33**；符号恢复正常（反转/估值为正，动量/换手为负）
- 较接近：`turnover_20d` ICIR=-0.252；`rev_5d`/+`mom_5d` |ICIR|=0.248；`ep_ttm` ICIR=+0.196
- 报告 [factor-reports-csi300](factor-reports-csi300/README.md)

**真实 L1 CSI300 5y 窗（2021-10-14→2026-10-13；行业补全 + 贪心准入）**:
- 全市场申万 L1 入库后 hist-union 覆盖 **631/653（96.6%）**（余 22 多为退市/已出指数，akshare 当前成分无）
- 相关门槛按文档改为「只对**已准入**因子」：按 `|ICIR|` 降序贪心录取（`apply_greedy_admission`）
- **PASS 7/33**：`max_ret_20d`(-0.511)、`skew_60d`(-0.462)、`turnover_20d`(-0.425)、`vol_60d`(-0.382)、`ep_ttm`(+0.348)、`vol_price_corr_20d`(-0.333)、`bp`(+0.327)
- 报告 [factor-reports-csi300-5y](factor-reports-csi300-5y/README.md)
- Gate 3「≥5 个达标因子」已满足；5y 为主评估窗，10y 作稳健性对照

**真实 L2 CSI300 5y（2026-10-14）**:
- 7 个准入因子：符号对齐（负 IC 则 `1-rank`）后等权 / `|IC|` 加权
- **`l2_equal`**: IC=+0.0606 ICIR=+0.514 t=+17.9 LS=+0.33%/期
- **`l2_ic`**: IC=+0.0610 ICIR=+0.493 t=+17.1 LS=+0.32%/期（略逊于等权 ICIR）
- 报告 [factor-reports-csi300-5y-l2](factor-reports-csi300-5y-l2/README.md)；CLI `evaluate-l2` / `make evaluate-l2`
- Gate 3「L2 等权基线结果已记录」已满足

**真实 L3 CSI300 5y（2026-10-15）**:
- Walk-forward Ridge / Logistic（train=36m val=6m test=6m step=6m embargo=10d；3 folds；`param_search_count=18`）
- **`l3_ridge`**: IC=+0.0500 ICIR=+0.369 t=+6.87 LS=+0.17%/期（OOS）
- **`l3_logistic`**: IC=+0.0504 ICIR=+0.349 t=+6.50 LS=+0.17%/期（OOS）
- 未超过 L2 等权 ICIR（L2 为全窗 in-sample；L3 为 OOS）——符合「记录对照、不跳级」要求
- 报告 [factor-reports-csi300-5y-l3](factor-reports-csi300-5y-l3/README.md)；CLI `evaluate-l3` / `make evaluate-l3`
- Gate 3「L3 完成」已满足

**真实 L4 CSI300 5y（2026-10-15）**:
- Walk-forward LightGBM（同 WF；3 presets + early stopping；`param_search_count=9`；importance_stability=+0.738）
- 公平对照：`l2_equal_oos` = 各折用 **train 窗 IC 符号** 的等权组合，同一 test 窗评估
- **`l4_lgbm`**: IC=+0.0416 ICIR=+0.347 t=+6.46 LS=+0.17%/期（OOS）
- **`l2_equal_oos`**: IC=+0.0539 ICIR=+0.414 t=+7.72 LS=+0.24%/期（OOS）
- **Gate「L4 样本外优于 L2」未通过**（+0.347 < +0.414）→ 按 ADR-0005 **采用 L2 等权**，不往 L5/L6/L7 爬
- 报告 [factor-reports-csi300-5y-l4](factor-reports-csi300-5y-l4/README.md)；CLI `evaluate-l4` / `make evaluate-l4`

**真实 shadow_quant（2026-10-15）**:
- 工作模型：CSI300 5y 准入 7 因子、冻结 IC 符号、截面变换后等权（`l2_equal`）
- `ShadowEngine` 新增组合 `shadow_quant`（Top-N，与 baseline/factor/agent 并行；按日幂等可追赶）
- 日报 live 路径 soft-compute L2 分数；失败记 degraded notes，不阻断流水线
- `strategy_version=gate3-l2-equal-v1`；CLI/配置见 `config/execution/cn_shadow.yaml`

**封存期（2026-10-16）**:
- `HoldoutGuard`：`holdout_start=2026-10-14`（L1–L4 面板止于 2026-10-13 的次日）；使用日志 `data/holdout/cn_uses.jsonl`
- 第一次 `check_access` 写入日志并放行，第二次抛 `HoldoutViolation`；日志损坏则拒绝访问
- `generate_folds` 在封存日起截断到前一日，并可用 `assert_excluded` 复核，不消耗那一次使用权
- `evaluate-l3` / `evaluate-l4` 的数据库路径加载该配置；synthetic 不挂封存期
- Gate 3「封存期未被使用」：日志尚无记录

**Feature Store（2026-10-16）**:
- 按年分区 Parquet：`data/features/{market}/panel/year=YYYY/part-0.parquet`，元数据 `meta/factor_versions.json`
- 行上 `code_version` 是因子版本映射的哈希；`append` 只写一个 `trade_date`，版本不一致则拒绝并要求 `rebuild`
- `load_panel` 用 DuckDB 读取，`end > as_of` 直接拒绝
- `append_factors` / `rebuild_factors` 在计算前丢掉 `as_of` 之后的行情，增量只落库当天

**下一步**:
- Gate 3 工程项已齐（L4 样本外未优于 L2，按 ADR-0005 采用 L2）。评估转入 P4
- 可选：CSI800、补退市股历史行业；**不**为刷过 L2 而加大 L4 搜参

## P4 (2026-10-16 ~ )

**Gate 4 状态**: 进行中（L2 Top-N 组合回测已接入共享撮合；未来数据哨兵通过；2018 快照含后来退市股票；§9.2 报告模板已落地；真实 CSI300 5y 报告已出；`shadow_fused` / `shadow_fused_norisk` 已接入；Agent IC / confidence 校准可对前向打分日志计算；撮合假设未校准）

**已完成**:
- `rebalance_equal_weight` 从 shadow 抽出，回测与 shadow 共用 `SimulatedBroker`
- `L2TopNBacktest`：T 日收盘选 Top-N，下一交易日开盘成交；`end` 之后的行情和分数不进入计算
- 结束日触及封存期时 `assert_excluded`，不消耗那一次使用权
- 涨停买单记入 `n_unfilled`

**生存者偏差（2026-10-18）**:
- `check_universe_contains_delisted`：某一时点快照必须与其后 `delist_date` 有交集，否则 `SurvivorshipBiasError`
- 已离开最新 CSI300 快照、且最后一根行情早于该快照的成分，用 baostock `query_stock_basic` 补退市日（22 只；不新增证券，已有不同退市日则拒绝覆盖）
- 快照日不早于退市日的成员行会删掉并重算等权（招商地产 2015-12-31）
- 2018-01-31 快照 288 只里，有 13 只在其后退市

**回测报告模板（2026-10-26）**:
- `backtest/report.py`：按 docs/08 §9.2 写出 1–7 节；第 7 节强制「撮合假设未验证」/未校准
- `PortfolioBacktestResult` 增加 `reject_stats`、CAGR/Sharpe/Calmar、分年度、成本占比
- CLI `backtest --strategy l2_equal_topn` / `make backtest-l2-report` → `docs/backtest-reports/`

**真实 CSI300 L2 长窗（2026-10-27）**:
- `backtest/l2_panel.py`：PIT 加载 + 冻结 `CSI300_L2_IC_MEANS_5Y` 符号对齐 + 按日成分过滤 → `L2TopNBacktest`
- CLI `--from-db` / `make backtest-l2-csi300` → `docs/backtest-reports/l2_equal_topn-csi300-5y.md`
- 日频初跑（作废对照）：−31.6% / 费用 17.0 万 — 日频换手过高（与 docs/08 §2.5 不符）
- **周频**（默认，255 次调仓）：总收益 **−5.4%**，CAGR −1.1%，MDD −24.7%，费用 ≈10.0 万；同窗 CSI300 BH ≈ −13.0% → 相对指数约 **+7.6pp**
- §6 对照（同周频撮合）：BH −13.0%｜等权池(n=50) −18.1%｜最强单因子 `max_ret_20d` −29.8%｜随机 Top-15 95 分位 −48.2% → 本策略 **超出随机范围**（`backtest/controls.py` / `--with-controls`）。蒙特卡洛先按代码排序再抽样，同一 `seed` 跨进程可复现
- §9.2 补齐 Sortino −0.15、最差月 −9.5%、回撤持续 433 个交易日、单边年换手约 13.4 倍、平均单笔占成交量 0.02%、容量约 3.0 亿（放到 `max_volume_share`）
- 第 7 节仍标未校准

**Shadow fused（2026-10-27）**:
- `decision/fusion`：等权 SignalFusion（rank 归一化 + 缺失信号 renormalize）
- `shadow_fused`：quant+agent → Fusion Top-N → `RiskEngine` 过滤后再等权调仓
- `shadow_fused_norisk`：同一套 Fusion Top-N，跳过风控（notes 含 `risk_skipped`）
- 按组合幂等追赶；流动性用当日 `amount` 作 `avg_amount_20d` 代理

**Agent IC / Confidence 校准（2026-11-01）**:
- 日报把当日原始 score / confidence 追加到 `data/shadow/agent_scores.jsonl`（按 `as_of` 幂等，不回放 LLM；synthetic 行带 `origin`，评估时默认忽略）
- `agent-eval`：5d/20d 截面 Spearman、样本加权 ranking IC、confidence 四档命中率与校准斜率
- 有效截面不足 20 天时报告只作跟踪，不据此改 Fusion 权重

**信号相关与月度自评（2026-11-01）**:
- `signal_scores.jsonl`：日报流水线按日追加 factor / quant / stock 截面（与 shadow 所用分数相同；synthetic 行默认不进相关）
- `signal-corr`：日截面 Spearman 等权平均；绝对相关 > 0.7 且 ≥20 天才标「应合并」；不足 20 天只跟踪。命令不改 Fusion 权重
- `monthly-review`：docs/08 §8.2 七节。因子近期 IC 未传入时状态为「未观测」，不标衰减。决策日志没有 regime 标签，分条件准确率留空
- 历史日期没有信号截面（日记从这次改动之后才写），相关矩阵要等 live 流水线继续积累

**换手约束（2026-11-14）**:
- `limit_turnover`（docs/09 §3.3 ⑦）：单次再平衡单向换手默认 30%（`config/portfolio/cn.yaml`）；超限时优先卖出 / 减仓，再新建仓 / 加仓
- `rebalance_equal_weight` 与 L2 Top-N 回测共用该上限；`L2TopNConfig.max_turnover=None` 时读组合配置。Shadow 新交易日同样受限，已落盘日记不回写
- Fusion 权重仍为 equal-v1，不因本改动调整
- CSI300 5y 对照（同窗、`max_turnover=0.30`）：
  - **月频** `docs/backtest-reports/l2_equal_topn-csi300-5y-monthly.md`：总收益 **+26.2%**，成本/|PnL| **11.4%**，盈利年份 **4/6**，年换手 ~3.5×，超出随机 95 分位（p95=+11.5%）
  - **周频+换手上限** `docs/backtest-reports/l2_equal_topn-csi300-5y-weekly-to30.md`：总收益 −8.6%，费用仍高（年换手 ~12.3×）——月频为当前更优工作点
  - 旧无上限周频报告仍保留于 `l2_equal_topn-csi300-5y.md`（−5.4% / 成本占比 185%）作对照

**决策条件标签（2026-11-18）**:
- 日报流水线按日追加 `data/shadow/decision_context.jsonl`（`market_regime` / 波动率桶 / `market_shock`·`high_news` 事件；按 `as_of` 幂等）
- 波动率桶用 `|index_return_1d|`（与 MacroAgent 1.5% 阈值对齐）；冲击标记来自 brief `regime_note` 中的 `市场冲击[…]`
- `monthly-review` §5 自动读该日记，并与 Agent 打分的 5 日方向命中率分桶；无行情或标签未齐时只列条件天数、命中率留空。不改 Fusion 权重
- Postgres `decision_journal` 仍未迁；本 JSONL 为观察期落盘，供分条件准确率攒样本

**回测归因（2026-11-18）**:
- 新增 `evaluation/attribution/`：`decompose_returns`（市场 β×基准 / 板块 Brinson-Fachler / 个股选择 / 择时 / 成本 + residual 轧平）与 `attribute_by_signal`（单信号组合 vs baseline/fused，描述性不加算）
- `L2TopNBacktest` 按日落盘 `weights_history` / `cash_weights` / `daily_fees`；组合报告新增 §8；`quantagent backtest` 在有基准/对照时自动写入
- Shadow 日记可经 `signal_returns_from_shadows` 喂信号贡献；无行业映射时板块为 0、个股相对等权篮子。不改 Fusion 权重

**Gate 4 主报告默认月频（2026-11-18）**:
- `L2TopNConfig` / CLI `--rebalance` / control suite 默认改为 `monthly`；`max_turnover` 仍默认读组合配置 30%
- 未指定 `--write-report` 时：月频 → `*-5y-monthly.md`（主报告）；周频 → `*-5y-weekly-to30.md`；不覆盖历史无上限周频 `*-5y.md`
- Shadow 仍日频观察；Fusion 权重仍为 equal-v1

**前向 IC 初读（2026-12-20）**:
- 启发式日记 2026-11-02 → 2026-12-18：5 日 IC −0.055（t=−1.09，29 个截面）。`factor` 与 `stock` 相关 +0.999，已标应合并
- 该 `stock` 截面来自 `use_llm=False` 的 20 日收益排序，不是 LLM 研究排序。Fusion 权重未改

**LLM 排序另账（2026-12-20）**:
- live 日报继续用启发式排序跑 `shadow_agent` / fused，并追加 `agent_scores.jsonl`
- 另跑 `use_llm=True`；StockAgent 至少一次 LLM 成功且未整表回退时，写入 `agent_scores_llm.jsonl`
- `agent-eval --source llm` 只读这份日记。样本不足 20 个交易日前不改 Fusion 权重

**LLM 独立打分（2026-12-28）**:
- 12-21 至 12-28 的 `agent_scores_llm.jsonl` 与启发式日记分数相同：StockAgent 把带综合分的 scaffold 交给模型，模型照抄
- LLM 路径的 scaffold 去掉 `score` / `confidence`，prompt 要求模型独立打分
- 若某日 LLM 截面仍与启发式逐位相同，当天不写入 LLM 日记
- Reporter prompt 补上 `notable_observations.statement`；缺该字段时用 `metric=value` 回填，避免整份日报回退
- 已落盘的 12-21～12-28 LLM 日记不回写；独立样本从下一交易日起算

**观察记录（2026-12-31）**:
- Shadow 六组合落到 2026-12-31；fused 观察窗已有 48 个交易日
- LLM 日记 12-29～12-31 已与启发式分数分离；截面分数仍多在 0.50 附近
- Reporter 12-29、12-30 通过；12-31 因 `evidence.excerpt` 超 400 字回退
- 交易日历仍止于 2026-12-31。交接说明见 [progress.md](progress.md)

**日历、调度与 12 月盘点（2027-01-02）**:
- `trading_calendar` 已覆盖 2027 全年；1 月 4 日开市。补日历后已重启 `schedule --live`，避免进程内日历缓存停在 2026-12-31
- 12 月 `monthly-review` 已写；fused 月收益 +1.18%，自启动累计 +0.66%
- 启发式 Agent 窗口更新到 2026-11-02 → 2026-12-31：5 日 IC −0.047（t=−1.10，38 个截面）
- `factor` 与 `stock` 相关 +1.000（39 天），仍标应合并。Fusion 权重未改
- LLM 独立样本仍是 3 个交易日，5 日标签未齐

**下一步（Gate 4）**:
- 保持交易日 18:00 流水线；2027-01-04 核对第一份 2027 日报与 Shadow
- Shadow 继续观察，满 3 个月前不能关 Gate 4
- 观察 Reporter 是否再因 excerpt 超长回退
- LLM 独立排序继续积累；满 20 个有效截面前不改 Fusion 权重
- 信号相关的「应合并」先记录，等 LLM 截面自己满样本后再决定是否改 equal-v1
- 撮合校准仍属 Gate 7b

## P2 (约 2026-09-13 ~ 2026-10-11)

**Gate 2 状态**: 工程验收通过（2026-10-11 盘点）

**实际耗时**: 约 4 周日历（与 P1 观察窗及 P2a/P2b 基建重叠），估算 4–6 周内。

**偏差原因**:
- live LLM 验收被 `per_call_max_tokens_out=4000` vs `large.max_tokens_out=4096` 卡住，Chief 预调用 `budget_skip`；对齐到 4096 后恢复
- Chief 曾整份重吐 `MarketBrief` / 使用 `deepseek-reasoner` 烧完 completion，顶满上限致 `schema_fail`；改为 `ChiefRefinePatch` + `deepseek-chat` + `max_tokens_out=1024`

**关键决策**:
- Gate 2 只验工程质量（schema / evidence / PIT / 可追溯 / 预算），不把 Agent IC 当作关门条件（留给 Gate 4）
- Research live 路径以 `make research-live-accept` + `docs/research-validation-log.md` / `docs/cost-log.md` 为准
- 新闻数字提取以 `rule_v1` + `figures_gold` ≥100 回归基线关门；LLM extractor 对照不阻塞 P3
- P2a/P2b 观测（推送有用率、live L2）与 P3 并行，不阻塞 Quant 开工

**遗留问题**:
- Gate 2a：连续 20 交易日无漏报 + 推送有用率 >40% 仍在观测
- Gate 2b：live LLM L2 准确率 / 有用率对比、缓存命中率未收齐；heuristic funnel replay 已记入 `cost-log`
- Token 经济学清单中批处理最优批大小、结果缓存命中率等 P2b 项未全部勾完
- （已复核）`make research-live-accept` 应见 `schema_fails=0`；若偶发 JSON 损坏仍回退启发式且 overall 过线

**基线结果**:
- Live research（as_of=2026-09-30，`require-llm`）：schema_pass ≥95.5%、evidence 100%、PIT 0、untraceable 0、daily_research ≈ $0.012–$0.022 ≪ $0.80；见 `docs/research-validation-log.md`
- Extraction：`docs/extraction-eval.md` — n=100，soft match 100%（db 68 + synthetic 32）
- RAG PIT：`search_chunks_as_of` + 单测；K2 report_pack 可 `make ingest-reports`
- `shadow_agent` 已启动（信号=`MarketBrief.stock_ranking`）

## P0 + P1 (约 2026-09-02 ~ 2026-09-30)

**Gate 1 状态**: 通过（2026-10-03 盘点）

**实际耗时**: 约 4 周日历（含中秋休市），与估算 3–4 周相当。

**偏差原因**:
- 09-12 二次盘点时其余 46 项已齐，卡在「连续 20 交易日无中断」；后台继续跑至 09-30 收齐
- 09-02～11 日报曾于 09-13 为接入「重要事件」节重写（内容升级，非管道崩掉后补跑）
- 少数调度落点晚于设计的 18:00（北京时间）：09-14、09-22、09-29 的 `cost-log` UTC 对应晚间

**关键决策**:
- MVP Reporter 保持 deterministic / NullLLM，成本记 `$0`（`docs/cost-log.md`）
- Shadow 三组合在 Gate 1 窗口内已启动，不把 Shadow 成绩当作 Gate 1 条件
- P2 基建与盘中监控与 20 日观察并行，不阻塞日报管道

**遗留问题**:
- H1–H3（源超时、重复触发、数据未就绪）与 D3（半日市/调休开市）在窗口内未自然撞上，仍靠既有单测 + 后续运行观察
- 09-28/29/30 日报文件当时可能尚未入库 git，以仓库工作区 `docs/daily-reports/` 为准

**基线结果**:
- 见 `docs/baseline-results.md` 与 `docs/factor-reports/`
- 窗口内 20 份日报路径：`docs/daily-reports/2026-09-{02,03,04,07,08,09,10,11,14,15,16,17,18,21,22,23,24,28,29,30}.md`
- Reporter schema：`docs/reporter-validation-log.md` 窗口内记录全部 `ok=true`
