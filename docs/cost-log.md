# LLM cost log

Append-only notes from ReporterAgent / later Agents
(allocation = ADR-0010 budget pool: daily_research | monitoring | news_extraction | adhoc).

| UTC | run_id | agent | allocation | model | mode | prompt | completion | USD |
|---|---|---|---|---|---|---:|---:|---:|
| 2026-09-12T07:21:14.027836+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-12T07:23:32.586709+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-12T07:23:54.266410+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-12T07:24:38.549589+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-12T07:25:05.215330+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-12T08:32:00.488366+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-12T08:34:56.747448+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-12T09:34:10.117767+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-13T05:13:26.093696+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-13T05:13:55.831922+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-13T05:14:55.315786+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-13T05:25:19.556067+00:00 | 20260904-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-13T05:25:21.810047+00:00 | 20260904-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-14T14:40:31.715573+00:00 | 20260914-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-14T14:46:07.104581+00:00 | 20260914-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-15T10:15:58.380617+00:00 | 20260915-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-16T10:18:42.081783+00:00 | 20260916-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-17T10:18:36.067385+00:00 | 20260917-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-18T10:18:45.328317+00:00 | 20260918-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-20T07:02:23.602625+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-21T10:26:08.710598+00:00 | 20260921-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-22T11:28:44.952524+00:00 | 20260922-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-23T10:16:42.356557+00:00 | 20260923-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-24T10:19:20.531613+00:00 | 20260924-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-28T10:18:56.888516+00:00 | 20260928-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-29T11:40:05.339505+00:00 | 20260929-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-30T10:07:17.696507+00:00 | 20260930-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |
| 2026-09-30T10:13:07.336493+00:00 | 20260930-cn-daily | reporter | daily_research | deterministic | deterministic | 0 | 0 | 0.0000 |

## Gate 2b funnel replay (2026-10-03)

Window: 2026-09-02 ... 2026-09-30 (20 CN sessions). Holdings: `600519.SH, 000858.SZ, 300750.SZ`. Mode: **heuristic**. Cutoff 18:00 Asia/Shanghai, flash lookback 24h.

| Gate 2b | Actual | Threshold | Result |
|---|---|---|---|
| L1 pass rate | 0.00% | < 5% | PASS |
| L2 → L3 rate | n/a | < 25% | n/a |
| L3 max / day | 0 | ≤ 10 | PASS |
| Monitor USD / day | $0.0000 | < $0.30 | PASS |
| L2 cache hit rate | n/a (heuristic L2 not cached) | > 15% | n/a |

Totals: scanned=2504 L1_pass=0 L2_rel=0 L2_deep=0 L3=0 USD=$0.0000 ($0.0000/day).

| as_of | scanned | L1 pass | L1 rate | L2 rel | L2 drop | L2 deep | L3 | ANN hits | cache hit/miss | USD | L2 mode | L3 mode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---|
| 2026-09-02 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-03 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 2 | 0/0 | $0.0000 | - | - |
| 2026-09-04 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 2 | 0/0 | $0.0000 | - | - |
| 2026-09-07 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-08 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-09 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-10 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-11 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 1 | 0/0 | $0.0000 | - | - |
| 2026-09-14 | 57 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-15 | 346 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-16 | 212 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-17 | 217 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-18 | 207 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-21 | 201 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-22 | 171 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-23 | 260 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-24 | 201 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-28 | 181 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-29 | 178 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-09-30 | 273 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |

- D-class corpus = news.source in (cls, em); em_announce is C-class and excluded from L1.
- Fetch window is PIT-closed: published_at in (cutoff-lookback, cutoff]; cls/em flash ingest in this DB starts 2026-09-12.
- One cycle per session (not 3-minute polling). Heuristic L2 does not write the analysis cache (LLM-only).
- L1 requires entity match AND keyword severity >= medium; holding-name mentions without keywords do not pass.
- Sessions=20; days with D-class flash=12.

## Gate 2 research-live (2026-09-30)

run_id=`20260930-cn-daily` mode=`heuristic` overall=FAIL

| Gate 2 | Actual | Threshold | Result |
|---|---|---|---|
| schema_pass_rate | 100.0% | >= 95% | PASS |
| evidence_coverage | 100% | 100% | PASS |
| pit_violations | 0 | 0 | PASS |
| avg_untraceable_per_agent | 0.00 | < 1 | PASS |
| daily_research_usd | $0.0000 | <= $0.80 | PASS |
| total_usd_vs_daily_cap | $0.0000 | <= $1.50 | PASS |
| llm_path | heuristic | llm (not heuristic) | FAIL |

| 2026-10-11T08:28:46.279090+00:00 | 20260930-cn-daily | macro | daily_research | deepseek-flash | llm | 998 | 750 | 0.0003 |
| 2026-10-11T08:28:47.212661+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1100 | 1061 | 0.0005 |
| 2026-10-11T08:28:47.751096+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1059 | 1190 | 0.0005 |
| 2026-10-11T08:28:47.970401+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1004 | 1160 | 0.0005 |
| 2026-10-11T08:28:48.006479+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 998 | 1101 | 0.0004 |
| 2026-10-11T08:28:48.500942+00:00 | 20260930-cn-daily | macro | daily_research | deepseek-flash | llm | 1965 | 719 | 0.0005 |
| 2026-10-11T08:28:50.429660+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2619 | 1052 | 0.0007 |
| 2026-10-11T08:28:51.325539+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2560 | 1092 | 0.0007 |
| 2026-10-11T08:28:51.514079+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2695 | 1205 | 0.0007 |
| 2026-10-11T08:28:51.610857+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2619 | 1151 | 0.0007 |
| 2026-10-11T08:28:55.330058+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1121 | 0.0005 |
| 2026-10-11T08:28:55.585795+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1167 | 0.0005 |
| 2026-10-11T08:28:55.667982+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1214 | 0.0005 |
| 2026-10-11T08:28:55.694422+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1102 | 0.0005 |
| 2026-10-11T08:28:58.874470+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2595 | 1112 | 0.0007 |
| 2026-10-11T08:28:59.129336+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2674 | 1205 | 0.0007 |
| 2026-10-11T08:28:59.814527+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1196 | 0.0005 |
| 2026-10-11T08:28:59.892309+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1245 | 0.0005 |
| 2026-10-11T08:29:02.463572+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1140 | 0.0005 |
| 2026-10-11T08:29:03.967077+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1071 | 1556 | 0.0006 |
| 2026-10-11T08:29:06.389938+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2628 | 1131 | 0.0007 |
| 2026-10-11T08:29:07.695851+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2877 | 1287 | 0.0008 |
| 2026-10-11T08:29:07.698976+00:00 | 20260930-cn-daily | chief | daily_research | budget_skip | budget_skip | 0 | 0 | 0.0000 |

## Gate 2 research-live (2026-09-30)

run_id=`20260930-cn-daily` mode=`llm` overall=PASS

| Gate 2 | Actual | Threshold | Result |
|---|---|---|---|
| schema_pass_rate | 100.0% | >= 95% | PASS |
| evidence_coverage | 100% | 100% | PASS |
| pit_violations | 0 | 0 | PASS |
| avg_untraceable_per_agent | 0.00 | < 1 | PASS |
| daily_research_usd | $0.0122 | <= $0.80 | PASS |
| total_usd_vs_daily_cap | $0.0122 | <= $1.50 | PASS |
| llm_path | llm | llm (not heuristic) | PASS |

| 2026-10-11T08:34:11.608135+00:00 | 20260930-cn-daily | macro | daily_research | deepseek-flash | llm | 998 | 794 | 0.0004 |
| 2026-10-11T08:34:12.295893+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 998 | 950 | 0.0004 |
| 2026-10-11T08:34:12.410253+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1059 | 1010 | 0.0004 |
| 2026-10-11T08:34:12.447123+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1100 | 1046 | 0.0004 |
| 2026-10-11T08:34:12.534181+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1004 | 989 | 0.0004 |
| 2026-10-11T08:34:14.253592+00:00 | 20260930-cn-daily | macro | daily_research | deepseek-flash | llm | 2310 | 750 | 0.0005 |
| 2026-10-11T08:34:15.356120+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2423 | 941 | 0.0006 |
| 2026-10-11T08:34:15.694037+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2468 | 980 | 0.0006 |
| 2026-10-11T08:34:19.069294+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1053 | 0.0004 |
| 2026-10-11T08:34:19.231204+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1116 | 0.0005 |
| 2026-10-11T08:34:19.517621+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1146 | 0.0005 |
| 2026-10-11T08:34:19.561662+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1125 | 0.0005 |
| 2026-10-11T08:34:22.957277+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2599 | 1116 | 0.0007 |
| 2026-10-11T08:34:23.219287+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1255 | 0.0005 |
| 2026-10-11T08:34:23.489554+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1201 | 0.0005 |
| 2026-10-11T08:34:23.581952+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1200 | 0.0005 |
| 2026-10-11T08:34:26.824412+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2731 | 1246 | 0.0007 |
| 2026-10-11T08:34:26.829566+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2680 | 1191 | 0.0007 |
| 2026-10-11T08:34:27.068770+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2681 | 1192 | 0.0007 |
| 2026-10-11T08:34:27.875517+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1071 | 1559 | 0.0006 |
| 2026-10-11T08:34:31.563345+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2841 | 1355 | 0.0008 |
| 2026-10-11T08:34:46.884279+00:00 | 20260930-cn-daily | chief | daily_research | deepseek-flash | llm | 2686 | 4096 | 0.0104 |

## Gate 2 research-live (2026-09-30)

run_id=`20260930-cn-daily` mode=`llm_partial` overall=PASS

| Gate 2 | Actual | Threshold | Result |
|---|---|---|---|
| schema_pass_rate | 95.5% | >= 95% | PASS |
| evidence_coverage | 100% | 100% | PASS |
| pit_violations | 0 | 0 | PASS |
| avg_untraceable_per_agent | 0.00 | < 1 | PASS |
| daily_research_usd | $0.0218 | <= $0.80 | PASS |
| total_usd_vs_daily_cap | $0.0218 | <= $1.50 | PASS |
| llm_path | llm_partial | llm (not heuristic) | PASS |

| 2026-10-11T08:57:10.650617+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1004 | 832 | 0.0004 |
| 2026-10-11T08:57:10.786573+00:00 | 20260930-cn-daily | macro | daily_research | deepseek-flash | llm | 998 | 710 | 0.0003 |
| 2026-10-11T08:57:11.345137+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 998 | 1002 | 0.0004 |
| 2026-10-11T08:57:11.378683+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1059 | 1019 | 0.0004 |
| 2026-10-11T08:57:11.558092+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1100 | 1054 | 0.0004 |
| 2026-10-11T08:57:13.339199+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2320 | 823 | 0.0006 |
| 2026-10-11T08:57:14.844126+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2475 | 993 | 0.0006 |
| 2026-10-11T08:57:14.863305+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2612 | 1045 | 0.0007 |
| 2026-10-11T08:57:18.232868+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 882 | 0.0004 |
| 2026-10-11T08:57:18.993653+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1132 | 0.0005 |
| 2026-10-11T08:57:19.180327+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1156 | 0.0005 |
| 2026-10-11T08:57:20.961840+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2382 | 887 | 0.0006 |
| 2026-10-11T08:57:21.015581+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1812 | 0.0007 |
| 2026-10-11T08:57:22.909088+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2630 | 1147 | 0.0007 |
| 2026-10-11T08:57:23.255927+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1134 | 0.0005 |
| 2026-10-11T08:57:24.901808+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1102 | 0.0005 |
| 2026-10-11T08:57:25.253352+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 3071 | 1312 | 0.0008 |
| 2026-10-11T08:57:26.978678+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1201 | 0.0005 |
| 2026-10-11T08:57:27.132001+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2618 | 1125 | 0.0007 |
| 2026-10-11T08:57:29.925312+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1071 | 1494 | 0.0006 |
| 2026-10-11T08:57:30.772263+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2681 | 1213 | 0.0007 |
| 2026-10-11T08:57:33.857880+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2776 | 1290 | 0.0007 |
| 2026-10-11T08:57:49.880093+00:00 | 20260930-cn-daily | chief | daily_research | deepseek-flash | llm | 2157 | 3562 | 0.0090 |
| 2026-10-11T08:58:07.062325+00:00 | 20260930-cn-daily | chief | daily_research | deepseek-flash | llm | 4239 | 4096 | 0.0113 |

## Gate 2 research-live (2026-09-30)

run_id=`20260930-cn-daily` mode=`llm_partial` overall=PASS

| Gate 2 | Actual | Threshold | Result |
|---|---|---|---|
| schema_pass_rate | 95.8% | >= 95% | PASS |
| evidence_coverage | 100% | 100% | PASS |
| pit_violations | 0 | 0 | PASS |
| avg_untraceable_per_agent | 0.00 | < 1 | PASS |
| daily_research_usd | $0.0323 | <= $0.80 | PASS |
| total_usd_vs_daily_cap | $0.0323 | <= $1.50 | PASS |
| llm_path | llm_partial | llm (not heuristic) | PASS |

| 2026-10-11T09:00:05.290646+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 998 | 826 | 0.0004 |
| 2026-10-11T09:00:05.500876+00:00 | 20260930-cn-daily | macro | daily_research | deepseek-flash | llm | 998 | 750 | 0.0003 |
| 2026-10-11T09:00:05.936948+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1059 | 1007 | 0.0004 |
| 2026-10-11T09:00:06.481543+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1100 | 1076 | 0.0005 |
| 2026-10-11T09:00:06.966563+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 1004 | 1137 | 0.0005 |
| 2026-10-11T09:00:07.858153+00:00 | 20260930-cn-daily | macro | daily_research | deepseek-flash | llm | 1825 | 706 | 0.0005 |
| 2026-10-11T09:00:08.099052+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2121 | 817 | 0.0005 |
| 2026-10-11T09:00:10.406926+00:00 | 20260930-cn-daily | industry | daily_research | deepseek-flash | llm | 2151 | 993 | 0.0006 |
| 2026-10-11T09:00:14.488567+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1062 | 0.0004 |
| 2026-10-11T09:00:14.652263+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1104 | 0.0005 |
| 2026-10-11T09:00:14.723399+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1056 | 1230 | 0.0005 |
| 2026-10-11T09:00:14.888899+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1203 | 0.0005 |
| 2026-10-11T09:00:18.604669+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2170 | 1151 | 0.0006 |
| 2026-10-11T09:00:18.941843+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1066 | 1167 | 0.0005 |
| 2026-10-11T09:00:19.089285+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1219 | 0.0005 |
| 2026-10-11T09:00:19.249804+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1070 | 1165 | 0.0005 |
| 2026-10-11T09:00:22.558537+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 1071 | 1202 | 0.0005 |
| 2026-10-11T09:00:23.259161+00:00 | 20260930-cn-daily | stock | daily_research | deepseek-flash | llm | 2185 | 1142 | 0.0006 |
| 2026-10-11T09:00:25.996573+00:00 | 20260930-cn-daily | chief | daily_research | deepseek-flash | llm | 2332 | 566 | 0.0005 |

## Gate 2 research-live (2026-09-30)

run_id=`20260930-cn-daily` mode=`llm` overall=PASS

| Gate 2 | Actual | Threshold | Result |
|---|---|---|---|
| schema_pass_rate | 100.0% | >= 95% | PASS |
| evidence_coverage | 100% | 100% | PASS |
| pit_violations | 0 | 0 | PASS |
| avg_untraceable_per_agent | 0.00 | < 1 | PASS |
| daily_research_usd | $0.0092 | <= $0.80 | PASS |
| total_usd_vs_daily_cap | $0.0092 | <= $1.50 | PASS |
| llm_path | llm | llm (not heuristic) | PASS |

| 2026-10-12T11:51:23.627899+00:00 | 20261012-cn-daily | reporter | daily_research | deepseek-flash | llm | 1958 | 1086 | 0.0006 |
| 2026-10-12T11:51:23.628905+00:00 | 20261012-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-13T10:01:34.471962+00:00 | 20261013-cn-daily | reporter | daily_research | deepseek-flash | llm | 1968 | 1223 | 0.0006 |
| 2026-10-13T10:01:34.471962+00:00 | 20261013-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-14T14:17:23.099972+00:00 | 20261014-cn-daily | reporter | daily_research | deepseek-flash | llm | 1958 | 1194 | 0.0006 |
| 2026-10-14T14:17:23.100980+00:00 | 20261014-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-15T10:01:30.809224+00:00 | 20261015-cn-daily | reporter | daily_research | deepseek-flash | llm | 1956 | 1184 | 0.0006 |
| 2026-10-15T10:01:30.815682+00:00 | 20261015-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-15T14:07:58.094157+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1283 | 1138 | 0.0005 |
| 2026-10-15T14:07:58.094157+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-15T14:13:11.118162+00:00 | 20261015-cn-daily | reporter | daily_research | deepseek-flash | llm | 2016 | 1009 | 0.0006 |
| 2026-10-15T14:13:11.119155+00:00 | 20261015-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-16T10:02:25.320260+00:00 | 20261016-cn-daily | reporter | daily_research | deepseek-flash | llm | 2026 | 1238 | 0.0006 |
| 2026-10-16T10:02:25.320260+00:00 | 20261016-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |

| 2026-10-19T10:03:01.350882+00:00 | 20261019-cn-daily | reporter | daily_research | deepseek-flash | llm | 2029 | 1183 | 0.0006 |
| 2026-10-19T10:03:01.351880+00:00 | 20261019-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-20T10:02:27.896189+00:00 | 20261020-cn-daily | reporter | daily_research | deepseek-flash | llm | 2027 | 1074 | 0.0006 |
| 2026-10-20T10:02:27.900205+00:00 | 20261020-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-21T10:01:31.356244+00:00 | 20261021-cn-daily | reporter | daily_research | deepseek-flash | llm | 2024 | 1022 | 0.0006 |
| 2026-10-21T10:01:31.359894+00:00 | 20261021-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |

## Gate 2b funnel replay (2026-10-26)

Window: 2026-10-22 ... 2026-10-26 (3 CN sessions). Holdings: `600519.SH, 000858.SZ, 300750.SZ`. Mode: **heuristic**. Cutoff 18:00 Asia/Shanghai, flash lookback 24h.

| Gate 2b | Actual | Threshold | Result |
|---|---|---|---|
| L1 pass rate | 0.00% | < 5% | PASS |
| L2 → L3 rate | n/a | < 25% | n/a |
| L3 max / day | 0 | ≤ 10 | PASS |
| Monitor USD / day | $0.0000 | < $0.30 | PASS |
| L2 cache hit rate | n/a (heuristic L2 not cached) | > 15% | n/a |

Totals: scanned=47 L1_pass=0 L2_rel=0 L2_deep=0 L3=0 USD=$0.0000 ($0.0000/day).

| as_of | scanned | L1 pass | L1 rate | L2 rel | L2 drop | L2 deep | L3 | ANN hits | cache hit/miss | USD | L2 mode | L3 mode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---|
| 2026-10-22 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-10-23 | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |
| 2026-10-26 | 47 | 0 | 0.00% | 0 | 0 | 0 | 0 | 0 | 0/0 | $0.0000 | - | - |

- D-class corpus = news.source in (cls, em); em_announce is C-class and excluded from L1.
- Fetch window is PIT-closed: published_at in (cutoff-lookback, cutoff]; cls/em flash ingest in this DB starts 2026-09-12.
- One cycle per session (not 3-minute polling). Heuristic L2 does not write the analysis cache (LLM-only).
- L1 requires entity match AND keyword severity >= medium; holding-name mentions without keywords do not pass.
- Sessions=3; days with D-class flash=1.
- Note: 2026-10-22/23/26 reporter USD rows were truncated by a prior funnel append bug and not reconstructed; see reporter-validation-log.
| 2026-10-27T10:03:09.243405+00:00 | 20261027-cn-daily | reporter | daily_research | deepseek-flash | llm | 2020 | 1093 | 0.0006 |
| 2026-10-27T10:03:09.244400+00:00 | 20261027-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-27T13:01:36.072661+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1030 | 0.0005 |
| 2026-10-27T13:01:36.073660+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-27T13:02:09.362724+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1145 | 0.0005 |
| 2026-10-27T13:02:09.362724+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-27T13:21:54.330569+00:00 | 20261027-cn-daily | reporter | daily_research | deepseek-flash | llm | 2149 | 1094 | 0.0006 |
| 2026-10-27T13:21:54.330569+00:00 | 20261027-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-28T10:01:50.495972+00:00 | 20261028-cn-daily | reporter | daily_research | deepseek-flash | llm | 2160 | 1131 | 0.0006 |
| 2026-10-28T10:01:50.496953+00:00 | 20261028-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-29T10:05:08.389211+00:00 | 20261029-cn-daily | reporter | daily_research | deepseek-flash | llm | 2157 | 1154 | 0.0006 |
| 2026-10-29T10:05:08.391212+00:00 | 20261029-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-10-30T10:02:07.955358+00:00 | 20261030-cn-daily | reporter | daily_research | deepseek-flash | llm | 2151 | 1164 | 0.0006 |
| 2026-10-30T10:02:07.955951+00:00 | 20261030-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T05:46:06.418957+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1166 | 0.0005 |
| 2026-11-01T05:46:06.419958+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T05:49:02.072060+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1117 | 0.0005 |
| 2026-11-01T05:49:02.072060+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T06:10:00.588195+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1159 | 0.0005 |
| 2026-11-01T06:10:00.588195+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T06:46:17.780793+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1075 | 0.0005 |
| 2026-11-01T06:46:17.781793+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T06:51:58.007132+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1150 | 0.0005 |
| 2026-11-01T06:51:58.007132+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T07:31:31.174069+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1095 | 0.0005 |
| 2026-11-01T07:31:31.174069+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T07:32:49.361977+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1082 | 0.0005 |
| 2026-11-01T07:32:49.362977+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T07:33:54.154621+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1102 | 0.0005 |
| 2026-11-01T07:33:54.160631+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-01T07:54:59.124943+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1412 | 1062 | 0.0005 |
| 2026-11-01T07:54:59.124943+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-02T10:02:06.636398+00:00 | 20261102-cn-daily | reporter | daily_research | deepseek-flash | llm | 2156 | 1164 | 0.0006 |
| 2026-11-02T10:02:06.638397+00:00 | 20261102-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-03T10:02:17.324751+00:00 | 20261103-cn-daily | reporter | daily_research | deepseek-flash | llm | 2149 | 1013 | 0.0006 |
| 2026-11-03T10:02:17.324751+00:00 | 20261103-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-04T10:03:56.461794+00:00 | 20261104-cn-daily | reporter | daily_research | deepseek-flash | llm | 2151 | 1021 | 0.0006 |
| 2026-11-04T10:03:56.463797+00:00 | 20261104-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-05T10:02:11.478243+00:00 | 20261105-cn-daily | reporter | daily_research | deepseek-flash | llm | 2147 | 1033 | 0.0006 |
| 2026-11-05T10:02:11.479246+00:00 | 20261105-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-06T10:02:45.883335+00:00 | 20261106-cn-daily | reporter | daily_research | deepseek-flash | llm | 2155 | 1305 | 0.0007 |
| 2026-11-06T10:02:45.884335+00:00 | 20261106-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-11T10:44:57.371408+00:00 | 20261109-cn-daily | reporter | daily_research | deepseek-flash | llm | 2156 | 1039 | 0.0006 |
| 2026-11-11T10:44:57.371408+00:00 | 20261109-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-11T10:48:32.034800+00:00 | 20261110-cn-daily | reporter | daily_research | deepseek-flash | llm | 2174 | 1092 | 0.0006 |
| 2026-11-11T10:48:32.034800+00:00 | 20261110-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-11T10:52:04.834728+00:00 | 20261111-cn-daily | reporter | daily_research | deepseek-flash | llm | 2152 | 1106 | 0.0006 |
| 2026-11-11T10:52:04.835721+00:00 | 20261111-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-14T01:42:24.337533+00:00 | 20261112-cn-daily | reporter | daily_research | deepseek-flash | llm | 2157 | 1119 | 0.0006 |
| 2026-11-14T01:42:24.338596+00:00 | 20261112-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-14T01:43:24.059930+00:00 | 20261113-cn-daily | reporter | daily_research | deepseek-flash | llm | 2153 | 1111 | 0.0006 |
| 2026-11-14T01:43:24.060931+00:00 | 20261113-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-16T10:02:56.506711+00:00 | 20261116-cn-daily | reporter | daily_research | deepseek-flash | llm | 2157 | 1129 | 0.0006 |
| 2026-11-16T10:02:56.520897+00:00 | 20261116-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-17T10:05:19.575955+00:00 | 20261117-cn-daily | reporter | daily_research | deepseek-flash | llm | 2157 | 1100 | 0.0006 |
| 2026-11-17T10:05:19.578240+00:00 | 20261117-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-18T10:02:11.915490+00:00 | 20261118-cn-daily | reporter | daily_research | deepseek-flash | llm | 2158 | 1337 | 0.0007 |
| 2026-11-18T10:02:11.920794+00:00 | 20261118-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-19T10:03:46.305989+00:00 | 20261119-cn-daily | reporter | daily_research | deepseek-flash | llm | 2160 | 1045 | 0.0006 |
| 2026-11-19T10:03:46.305989+00:00 | 20261119-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-20T10:01:54.536078+00:00 | 20261120-cn-daily | reporter | daily_research | deepseek-flash | llm | 2157 | 1018 | 0.0006 |
| 2026-11-20T10:01:54.538510+00:00 | 20261120-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-24T10:01:59.680705+00:00 | 20261124-cn-daily | reporter | daily_research | deepseek-flash | llm | 2158 | 1338 | 0.0007 |
| 2026-11-24T10:01:59.680705+00:00 | 20261124-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-24T13:53:56.459718+00:00 | 20261123-cn-daily | reporter | daily_research | deepseek-flash | llm | 2165 | 1190 | 0.0006 |
| 2026-11-24T13:53:56.460725+00:00 | 20261123-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-24T14:03:25.245581+00:00 | 20261124-cn-daily | reporter | daily_research | deepseek-flash | llm | 2159 | 1002 | 0.0006 |
| 2026-11-24T14:03:25.246587+00:00 | 20261124-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-28T01:00:33.556427+00:00 | 20261125-cn-daily | reporter | daily_research | deepseek-flash | llm | 2163 | 971 | 0.0006 |
| 2026-11-28T01:00:33.557427+00:00 | 20261125-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-28T01:01:31.777341+00:00 | 20261126-cn-daily | reporter | daily_research | deepseek-flash | llm | 2155 | 1071 | 0.0006 |
| 2026-11-28T01:01:31.779892+00:00 | 20261126-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-28T01:02:46.916722+00:00 | 20261127-cn-daily | reporter | daily_research | deepseek-flash | llm | 2155 | 1323 | 0.0007 |
| 2026-11-28T01:02:46.920148+00:00 | 20261127-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-28T01:07:28.320323+00:00 | 20261127-cn-daily | reporter | daily_research | deepseek-flash | llm | 2155 | 1091 | 0.0006 |
| 2026-11-28T01:07:28.321435+00:00 | 20261127-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-11-30T11:28:47.879678+00:00 | 20261130-cn-daily | reporter | daily_research | deepseek-flash | llm | 2156 | 1185 | 0.0006 |
| 2026-11-30T11:28:47.879678+00:00 | 20261130-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-01T10:02:17.091054+00:00 | 20261201-cn-daily | reporter | daily_research | deepseek-flash | llm | 2162 | 1056 | 0.0006 |
| 2026-12-01T10:02:17.091054+00:00 | 20261201-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-02T10:05:02.621989+00:00 | 20261202-cn-daily | reporter | daily_research | deepseek-flash | llm | 2155 | 1200 | 0.0006 |
| 2026-12-02T10:05:02.621989+00:00 | 20261202-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-03T10:03:35.669216+00:00 | 20261203-cn-daily | reporter | daily_research | deepseek-flash | llm | 2173 | 993 | 0.0006 |
| 2026-12-03T10:03:35.669216+00:00 | 20261203-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-05T05:52:33.546644+00:00 | 20261204-cn-daily | reporter | daily_research | deepseek-flash | llm | 2161 | 1147 | 0.0006 |
| 2026-12-05T05:52:33.546644+00:00 | 20261204-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-07T10:52:53.765955+00:00 | 20261207-cn-daily | reporter | daily_research | deepseek-flash | llm | 2157 | 1064 | 0.0006 |
| 2026-12-07T10:52:53.765955+00:00 | 20261207-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-08T10:12:10.462480+00:00 | 20261208-cn-daily | reporter | daily_research | deepseek-flash | llm | 2153 | 1087 | 0.0006 |
| 2026-12-08T10:12:10.462480+00:00 | 20261208-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-09T10:56:54.463289+00:00 | 20261209-cn-daily | reporter | daily_research | deepseek-flash | llm | 2149 | 1029 | 0.0006 |
| 2026-12-09T10:56:54.468817+00:00 | 20261209-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-10T10:01:34.670813+00:00 | 20261210-cn-daily | reporter | daily_research | deepseek-flash | llm | 2153 | 1105 | 0.0006 |
| 2026-12-10T10:01:34.670813+00:00 | 20261210-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-12T03:50:52.099005+00:00 | 20261211-cn-daily | reporter | daily_research | deepseek-flash | llm | 2163 | 1241 | 0.0007 |
| 2026-12-12T03:50:52.102746+00:00 | 20261211-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-14T10:02:18.517158+00:00 | 20261214-cn-daily | reporter | daily_research | deepseek-flash | llm | 2152 | 1089 | 0.0006 |
| 2026-12-14T10:02:18.526208+00:00 | 20261214-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-15T10:04:35.371384+00:00 | 20261215-cn-daily | reporter | daily_research | deepseek-flash | llm | 2159 | 1062 | 0.0006 |
| 2026-12-15T10:04:35.373383+00:00 | 20261215-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-16T10:01:47.739124+00:00 | 20261216-cn-daily | reporter | daily_research | deepseek-flash | llm | 2162 | 1287 | 0.0007 |
| 2026-12-16T10:01:47.740701+00:00 | 20261216-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-17T10:03:46.764214+00:00 | 20261217-cn-daily | reporter | daily_research | deepseek-flash | llm | 2158 | 1274 | 0.0007 |
| 2026-12-17T10:03:46.766213+00:00 | 20261217-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-18T10:23:45.859940+00:00 | 20261218-cn-daily | reporter | daily_research | deepseek-flash | llm | 2158 | 1064 | 0.0006 |
| 2026-12-18T10:23:45.860940+00:00 | 20261218-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-20T02:28:50.729175+00:00 | 20260901-cn-daily | reporter | daily_research | deepseek-flash | llm | 1421 | 1004 | 0.0005 |
| 2026-12-20T02:28:50.729175+00:00 | 20260901-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-21T10:01:48.662582+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 1007 | 855 | 0.0004 |
| 2026-12-21T10:01:48.883063+00:00 | 20261221-cn-daily | macro | daily_research | deepseek-flash | llm | 1002 | 752 | 0.0004 |
| 2026-12-21T10:01:49.192702+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 1063 | 900 | 0.0004 |
| 2026-12-21T10:01:49.243654+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 1110 | 1070 | 0.0005 |
| 2026-12-21T10:01:49.754385+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 1220 | 1142 | 0.0005 |
| 2026-12-21T10:01:50.210401+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 1113 | 1396 | 0.0005 |
| 2026-12-21T10:01:50.602942+00:00 | 20261221-cn-daily | macro | daily_research | deepseek-flash | llm | 1829 | 721 | 0.0005 |
| 2026-12-21T10:01:50.882431+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 2136 | 826 | 0.0005 |
| 2026-12-21T10:01:51.344169+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 2188 | 887 | 0.0006 |
| 2026-12-21T10:01:51.659622+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 2253 | 1079 | 0.0006 |
| 2026-12-21T10:01:52.880512+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 2369 | 1194 | 0.0007 |
| 2026-12-21T10:01:53.249399+00:00 | 20261221-cn-daily | industry | daily_research | deepseek-flash | llm | 2266 | 1166 | 0.0006 |
| 2026-12-21T10:01:55.849756+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1088 | 973 | 0.0004 |
| 2026-12-21T10:01:56.032133+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1088 | 851 | 0.0004 |
| 2026-12-21T10:01:56.497157+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1088 | 1107 | 0.0005 |
| 2026-12-21T10:01:57.218875+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1456 | 0.0006 |
| 2026-12-21T10:01:58.456027+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2201 | 972 | 0.0006 |
| 2026-12-21T10:01:58.555826+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2202 | 1013 | 0.0006 |
| 2026-12-21T10:01:59.541561+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2083 | 965 | 0.0006 |
| 2026-12-21T10:01:59.637446+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2206 | 1251 | 0.0007 |
| 2026-12-21T10:02:01.529783+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1122 | 0.0005 |
| 2026-12-21T10:02:01.605520+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1206 | 0.0005 |
| 2026-12-21T10:02:02.769769+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1164 | 0.0005 |
| 2026-12-21T10:02:03.276431+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1446 | 0.0006 |
| 2026-12-21T10:02:03.951067+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2198 | 971 | 0.0006 |
| 2026-12-21T10:02:04.250394+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2202 | 1021 | 0.0006 |
| 2026-12-21T10:02:05.028123+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 926 | 0.0005 |
| 2026-12-21T10:02:05.506324+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 918 | 0.0005 |
| 2026-12-21T10:02:06.446622+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1091 | 1066 | 0.0005 |
| 2026-12-21T10:02:07.343652+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1130 | 0.0005 |
| 2026-12-21T10:02:07.640207+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1077 | 0.0005 |
| 2026-12-21T10:02:08.304621+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1073 | 0.0005 |
| 2026-12-21T10:02:08.714154+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 919 | 0.0004 |
| 2026-12-21T10:02:09.885041+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2203 | 1019 | 0.0006 |
| 2026-12-21T10:02:10.209813+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2200 | 971 | 0.0006 |
| 2026-12-21T10:02:10.874929+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2197 | 967 | 0.0006 |
| 2026-12-21T10:02:11.144776+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2189 | 974 | 0.0006 |
| 2026-12-21T10:02:12.943560+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1229 | 0.0005 |
| 2026-12-21T10:02:13.258738+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1186 | 0.0005 |
| 2026-12-21T10:02:15.504184+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 931 | 0.0005 |
| 2026-12-21T10:02:15.733225+00:00 | 20261221-cn-daily | stock | daily_research | deepseek-flash | llm | 2197 | 1013 | 0.0006 |
| 2026-12-21T10:02:17.757728+00:00 | 20261221-cn-daily | chief | daily_research | deepseek-flash | llm | 3292 | 497 | 0.0006 |
| 2026-12-21T10:02:21.078559+00:00 | 20261221-cn-daily | reporter | daily_research | deepseek-flash | llm | 2160 | 1096 | 0.0006 |
| 2026-12-21T10:02:21.079093+00:00 | 20261221-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-22T10:02:05.802116+00:00 | 20261222-cn-daily | macro | daily_research | deepseek-flash | llm | 996 | 701 | 0.0003 |
| 2026-12-22T10:02:06.438891+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 1061 | 898 | 0.0004 |
| 2026-12-22T10:02:06.899137+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 1011 | 927 | 0.0004 |
| 2026-12-22T10:02:07.139703+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 1000 | 966 | 0.0004 |
| 2026-12-22T10:02:07.570936+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 1114 | 1108 | 0.0005 |
| 2026-12-22T10:02:07.666617+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 1229 | 1271 | 0.0005 |
| 2026-12-22T10:02:09.594677+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 2188 | 889 | 0.0006 |
| 2026-12-22T10:02:10.114838+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 2163 | 918 | 0.0006 |
| 2026-12-22T10:02:10.665329+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 2146 | 959 | 0.0006 |
| 2026-12-22T10:02:11.635306+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 2253 | 1066 | 0.0006 |
| 2026-12-22T10:02:12.081711+00:00 | 20261222-cn-daily | industry | daily_research | deepseek-flash | llm | 2371 | 1263 | 0.0007 |
| 2026-12-22T10:02:15.494255+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1083 | 794 | 0.0004 |
| 2026-12-22T10:02:15.852833+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 918 | 0.0004 |
| 2026-12-22T10:02:16.219924+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1083 | 1043 | 0.0004 |
| 2026-12-22T10:02:16.609614+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1081 | 1034 | 0.0004 |
| 2026-12-22T10:02:19.131430+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2187 | 972 | 0.0006 |
| 2026-12-22T10:02:19.924928+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2198 | 1058 | 0.0006 |
| 2026-12-22T10:02:20.867962+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1168 | 0.0005 |
| 2026-12-22T10:02:21.139245+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1392 | 0.0005 |
| 2026-12-22T10:02:23.149418+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1054 | 0.0004 |
| 2026-12-22T10:02:24.204515+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2203 | 1021 | 0.0006 |
| 2026-12-22T10:02:24.550271+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 974 | 0.0006 |
| 2026-12-22T10:02:24.819363+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1016 | 0.0004 |
| 2026-12-22T10:02:27.100264+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2207 | 1145 | 0.0006 |
| 2026-12-22T10:02:28.340571+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1214 | 0.0005 |
| 2026-12-22T10:02:28.597228+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1041 | 0.0004 |
| 2026-12-22T10:02:29.122483+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 919 | 0.0004 |
| 2026-12-22T10:02:30.418589+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 986 | 0.0004 |
| 2026-12-22T10:02:31.450267+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2022 | 909 | 0.0005 |
| 2026-12-22T10:02:32.323703+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2206 | 1024 | 0.0006 |
| 2026-12-22T10:02:33.494540+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1215 | 0.0005 |
| 2026-12-22T10:02:33.885715+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2200 | 977 | 0.0006 |
| 2026-12-22T10:02:36.352300+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 853 | 0.0004 |
| 2026-12-22T10:02:36.672066+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 925 | 0.0005 |
| 2026-12-22T10:02:37.319830+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1428 | 0.0006 |
| 2026-12-22T10:02:40.867717+00:00 | 20261222-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 921 | 0.0005 |
| 2026-12-22T10:02:43.876064+00:00 | 20261222-cn-daily | chief | daily_research | deepseek-flash | llm | 3350 | 446 | 0.0006 |
| 2026-12-22T10:02:46.155670+00:00 | 20261222-cn-daily | chief | daily_research | deepseek-flash | llm | 4013 | 450 | 0.0007 |
| 2026-12-22T10:02:50.810336+00:00 | 20261222-cn-daily | reporter | daily_research | deepseek-flash | llm | 2150 | 1027 | 0.0006 |
| 2026-12-22T10:02:50.810336+00:00 | 20261222-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-23T10:02:08.224700+00:00 | 20261223-cn-daily | macro | daily_research | deepseek-flash | llm | 1001 | 706 | 0.0003 |
| 2026-12-23T10:02:09.102994+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 1005 | 783 | 0.0004 |
| 2026-12-23T10:02:09.580922+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 1112 | 954 | 0.0004 |
| 2026-12-23T10:02:09.773482+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 1119 | 965 | 0.0004 |
| 2026-12-23T10:02:10.219972+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 1004 | 945 | 0.0004 |
| 2026-12-23T10:02:11.306852+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 1230 | 1194 | 0.0005 |
| 2026-12-23T10:02:13.872427+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 2152 | 897 | 0.0006 |
| 2026-12-23T10:02:14.735490+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 2238 | 949 | 0.0006 |
| 2026-12-23T10:02:15.744927+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 2140 | 921 | 0.0006 |
| 2026-12-23T10:02:15.757939+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 2247 | 988 | 0.0006 |
| 2026-12-23T10:02:17.766023+00:00 | 20261223-cn-daily | industry | daily_research | deepseek-flash | llm | 2369 | 1225 | 0.0007 |
| 2026-12-23T10:02:23.573942+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1088 | 982 | 0.0004 |
| 2026-12-23T10:02:23.678239+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1083 | 1038 | 0.0004 |
| 2026-12-23T10:02:23.796649+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1088 | 1046 | 0.0004 |
| 2026-12-23T10:02:24.760614+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1083 | 1130 | 0.0005 |
| 2026-12-23T10:02:28.997828+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2199 | 968 | 0.0006 |
| 2026-12-23T10:02:29.090599+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2202 | 1030 | 0.0006 |
| 2026-12-23T10:02:29.361192+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2204 | 1040 | 0.0006 |
| 2026-12-23T10:02:30.447434+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2204 | 1052 | 0.0006 |
| 2026-12-23T10:02:34.775044+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1014 | 0.0004 |
| 2026-12-23T10:02:35.524052+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1122 | 0.0005 |
| 2026-12-23T10:02:35.639076+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1136 | 0.0005 |
| 2026-12-23T10:02:36.152239+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 928 | 0.0004 |
| 2026-12-23T10:02:40.036655+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2202 | 1018 | 0.0006 |
| 2026-12-23T10:02:40.723577+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 790 | 0.0004 |
| 2026-12-23T10:02:40.894059+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2204 | 1017 | 0.0006 |
| 2026-12-23T10:02:41.100104+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2211 | 1039 | 0.0006 |
| 2026-12-23T10:02:46.089426+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 985 | 0.0004 |
| 2026-12-23T10:02:46.137314+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1162 | 0.0005 |
| 2026-12-23T10:02:47.279904+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1215 | 0.0005 |
| 2026-12-23T10:02:47.806767+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1258 | 0.0005 |
| 2026-12-23T10:02:51.520422+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2199 | 976 | 0.0006 |
| 2026-12-23T10:02:51.612692+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2209 | 1041 | 0.0006 |
| 2026-12-23T10:02:52.299188+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 921 | 0.0005 |
| 2026-12-23T10:02:53.321580+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2208 | 1040 | 0.0006 |
| 2026-12-23T10:02:56.501407+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 919 | 0.0004 |
| 2026-12-23T10:02:57.328898+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1072 | 0.0005 |
| 2026-12-23T10:03:01.405366+00:00 | 20261223-cn-daily | stock | daily_research | deepseek-flash | llm | 2189 | 984 | 0.0006 |
| 2026-12-23T10:03:05.065546+00:00 | 20261223-cn-daily | chief | daily_research | deepseek-flash | llm | 3296 | 515 | 0.0006 |
| 2026-12-23T10:03:07.691986+00:00 | 20261223-cn-daily | chief | daily_research | deepseek-flash | llm | 4035 | 519 | 0.0007 |
| 2026-12-23T10:03:15.577013+00:00 | 20261223-cn-daily | reporter | daily_research | deepseek-flash | llm | 2156 | 1340 | 0.0007 |
| 2026-12-23T10:03:15.593028+00:00 | 20261223-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-24T10:02:48.518787+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 1005 | 853 | 0.0004 |
| 2026-12-24T10:02:48.758257+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 1112 | 958 | 0.0004 |
| 2026-12-24T10:02:49.074966+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 1003 | 897 | 0.0004 |
| 2026-12-24T10:02:49.457856+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 1007 | 1094 | 0.0004 |
| 2026-12-24T10:02:49.920008+00:00 | 20261224-cn-daily | macro | daily_research | deepseek-flash | llm | 1007 | 708 | 0.0003 |
| 2026-12-24T10:02:51.337049+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 1228 | 1092 | 0.0005 |
| 2026-12-24T10:02:51.432531+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 2146 | 888 | 0.0005 |
| 2026-12-24T10:02:52.248856+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 2132 | 820 | 0.0005 |
| 2026-12-24T10:02:52.966183+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 2238 | 949 | 0.0006 |
| 2026-12-24T10:02:53.887763+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 2357 | 1083 | 0.0006 |
| 2026-12-24T10:02:54.846425+00:00 | 20261224-cn-daily | industry | daily_research | deepseek-flash | llm | 2162 | 1091 | 0.0006 |
| 2026-12-24T10:02:57.877768+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1078 | 1035 | 0.0004 |
| 2026-12-24T10:02:57.942194+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1083 | 793 | 0.0004 |
| 2026-12-24T10:03:00.239881+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 919 | 0.0004 |
| 2026-12-24T10:03:00.634747+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1211 | 0.0005 |
| 2026-12-24T10:03:01.353830+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1088 | 1396 | 0.0005 |
| 2026-12-24T10:03:03.015131+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 930 | 0.0005 |
| 2026-12-24T10:03:03.145690+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2190 | 1136 | 0.0006 |
| 2026-12-24T10:03:04.905169+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2189 | 974 | 0.0006 |
| 2026-12-24T10:03:05.397814+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2017 | 905 | 0.0005 |
| 2026-12-24T10:03:05.782464+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 843 | 0.0004 |
| 2026-12-24T10:03:07.673847+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1084 | 0.0005 |
| 2026-12-24T10:03:07.761405+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 919 | 0.0004 |
| 2026-12-24T10:03:07.965714+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1041 | 0.0004 |
| 2026-12-24T10:03:10.248369+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2204 | 1019 | 0.0006 |
| 2026-12-24T10:03:11.283572+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1221 | 0.0005 |
| 2026-12-24T10:03:12.206912+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2189 | 972 | 0.0006 |
| 2026-12-24T10:03:12.300184+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2195 | 926 | 0.0006 |
| 2026-12-24T10:03:12.938684+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1075 | 0.0005 |
| 2026-12-24T10:03:15.142596+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1032 | 0.0004 |
| 2026-12-24T10:03:15.223017+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2198 | 970 | 0.0006 |
| 2026-12-24T10:03:15.442704+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 910 | 0.0005 |
| 2026-12-24T10:03:17.830445+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2203 | 1026 | 0.0006 |
| 2026-12-24T10:03:18.082504+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1143 | 0.0005 |
| 2026-12-24T10:03:19.071038+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1101 | 0.0005 |
| 2026-12-24T10:03:20.887571+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2206 | 1134 | 0.0006 |
| 2026-12-24T10:03:20.919333+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1215 | 0.0005 |
| 2026-12-24T10:03:21.812012+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2208 | 1037 | 0.0006 |
| 2026-12-24T10:03:24.937190+00:00 | 20261224-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 910 | 0.0005 |
| 2026-12-24T10:03:27.655509+00:00 | 20261224-cn-daily | chief | daily_research | deepseek-flash | llm | 3244 | 425 | 0.0006 |
| 2026-12-24T10:03:31.271706+00:00 | 20261224-cn-daily | reporter | daily_research | deepseek-flash | llm | 2165 | 1062 | 0.0006 |
| 2026-12-24T10:03:31.281587+00:00 | 20261224-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-25T10:01:35.040439+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 1061 | 922 | 0.0004 |
| 2026-12-25T10:01:35.948110+00:00 | 20261225-cn-daily | macro | daily_research | deepseek-flash | llm | 1001 | 700 | 0.0003 |
| 2026-12-25T10:01:36.363644+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 1005 | 829 | 0.0004 |
| 2026-12-25T10:01:37.314843+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 1229 | 1089 | 0.0005 |
| 2026-12-25T10:01:37.446780+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 1005 | 950 | 0.0004 |
| 2026-12-25T10:01:37.867741+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 2199 | 913 | 0.0006 |
| 2026-12-25T10:01:38.485206+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 2132 | 820 | 0.0005 |
| 2026-12-25T10:01:39.203652+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 1215 | 1349 | 0.0005 |
| 2026-12-25T10:01:40.131933+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 2143 | 910 | 0.0006 |
| 2026-12-25T10:01:42.157481+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 2357 | 1080 | 0.0006 |
| 2026-12-25T10:01:42.209651+00:00 | 20261225-cn-daily | industry | daily_research | deepseek-flash | llm | 2372 | 1288 | 0.0007 |
| 2026-12-25T10:01:45.332200+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1121 | 0.0005 |
| 2026-12-25T10:01:46.257352+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1476 | 0.0006 |
| 2026-12-25T10:01:46.834319+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1078 | 848 | 0.0004 |
| 2026-12-25T10:01:47.316723+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1089 | 1013 | 0.0004 |
| 2026-12-25T10:01:47.679283+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2194 | 926 | 0.0006 |
| 2026-12-25T10:01:48.585447+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 926 | 0.0005 |
| 2026-12-25T10:01:50.275011+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1209 | 0.0005 |
| 2026-12-25T10:01:50.641463+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1216 | 0.0005 |
| 2026-12-25T10:01:51.251454+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2196 | 964 | 0.0006 |
| 2026-12-25T10:01:51.492523+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1047 | 0.0004 |
| 2026-12-25T10:01:53.627105+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 932 | 0.0004 |
| 2026-12-25T10:01:54.323517+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 910 | 0.0005 |
| 2026-12-25T10:01:55.317291+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 915 | 0.0005 |
| 2026-12-25T10:01:56.138084+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2195 | 923 | 0.0006 |
| 2026-12-25T10:01:56.466188+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2206 | 1041 | 0.0006 |
| 2026-12-25T10:01:56.849002+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1023 | 0.0004 |
| 2026-12-25T10:01:59.258285+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1082 | 0.0005 |
| 2026-12-25T10:01:59.529998+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1076 | 0.0005 |
| 2026-12-25T10:02:00.006533+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1209 | 0.0005 |
| 2026-12-25T10:02:00.707432+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1091 | 1062 | 0.0005 |
| 2026-12-25T10:02:01.998524+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2209 | 1038 | 0.0006 |
| 2026-12-25T10:02:02.621829+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2207 | 1035 | 0.0006 |
| 2026-12-25T10:02:03.163407+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2204 | 1012 | 0.0006 |
| 2026-12-25T10:02:04.057780+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2199 | 974 | 0.0006 |
| 2026-12-25T10:02:05.479355+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1117 | 0.0005 |
| 2026-12-25T10:02:07.060389+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 986 | 0.0004 |
| 2026-12-25T10:02:09.466161+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2198 | 1021 | 0.0006 |
| 2026-12-25T10:02:09.958301+00:00 | 20261225-cn-daily | stock | daily_research | deepseek-flash | llm | 2199 | 975 | 0.0006 |
| 2026-12-25T10:02:12.017742+00:00 | 20261225-cn-daily | chief | daily_research | deepseek-flash | llm | 3272 | 517 | 0.0006 |
| 2026-12-25T10:02:13.832228+00:00 | 20261225-cn-daily | chief | daily_research | deepseek-flash | llm | 4007 | 528 | 0.0007 |
| 2026-12-25T10:02:20.418472+00:00 | 20261225-cn-daily | reporter | daily_research | deepseek-flash | llm | 2165 | 1132 | 0.0006 |
| 2026-12-25T10:02:20.418472+00:00 | 20261225-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-28T12:02:22.574569+00:00 | 20261228-cn-daily | macro | daily_research | deepseek-flash | llm | 1002 | 710 | 0.0003 |
| 2026-12-28T12:02:22.980473+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 1001 | 970 | 0.0004 |
| 2026-12-28T12:02:23.222698+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 1066 | 997 | 0.0004 |
| 2026-12-28T12:02:23.976131+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 1064 | 1150 | 0.0005 |
| 2026-12-28T12:02:24.609885+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 1227 | 1471 | 0.0006 |
| 2026-12-28T12:02:25.803998+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 2152 | 936 | 0.0006 |
| 2026-12-28T12:02:26.398061+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 1214 | 1113 | 0.0005 |
| 2026-12-28T12:02:26.962860+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 2220 | 1041 | 0.0006 |
| 2026-12-28T12:02:29.256997+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 2354 | 1164 | 0.0007 |
| 2026-12-28T12:02:30.263845+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 2202 | 980 | 0.0006 |
| 2026-12-28T12:02:32.183774+00:00 | 20261228-cn-daily | industry | daily_research | deepseek-flash | llm | 2370 | 1317 | 0.0007 |
| 2026-12-28T12:02:34.902321+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 809 | 0.0004 |
| 2026-12-28T12:02:35.421333+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1088 | 1052 | 0.0004 |
| 2026-12-28T12:02:36.146020+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1457 | 0.0006 |
| 2026-12-28T12:02:37.883376+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1068 | 0.0005 |
| 2026-12-28T12:02:38.146680+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1083 | 997 | 0.0004 |
| 2026-12-28T12:02:38.980878+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 2022 | 971 | 0.0006 |
| 2026-12-28T12:02:41.518385+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 796 | 0.0004 |
| 2026-12-28T12:02:41.553283+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 2205 | 1067 | 0.0006 |
| 2026-12-28T12:02:42.795521+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1381 | 0.0005 |
| 2026-12-28T12:02:42.928228+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 919 | 0.0004 |
| 2026-12-28T12:02:44.281421+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1091 | 1059 | 0.0004 |
| 2026-12-28T12:02:45.639591+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 975 | 0.0006 |
| 2026-12-28T12:02:45.851693+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 2189 | 971 | 0.0006 |
| 2026-12-28T12:02:47.593022+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 1031 | 0.0004 |
| 2026-12-28T12:02:48.281003+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1089 | 1421 | 0.0006 |
| 2026-12-28T12:02:48.923851+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 940 | 0.0004 |
| 2026-12-28T12:02:48.972186+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 1307 | 0.0005 |
| 2026-12-28T12:02:49.971617+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 2195 | 970 | 0.0006 |
| 2026-12-28T12:02:51.737027+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 2024 | 910 | 0.0005 |
| 2026-12-28T12:02:53.571889+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 2016 | 914 | 0.0005 |
| 2026-12-28T12:02:54.828162+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1092 | 911 | 0.0004 |
| 2026-12-28T12:02:55.908316+00:00 | 20261228-cn-daily | stock | daily_research | deepseek-flash | llm | 1093 | 908 | 0.0004 |
| 2026-12-28T12:02:59.677293+00:00 | 20261228-cn-daily | chief | daily_research | deepseek-flash | llm | 3375 | 485 | 0.0006 |
| 2026-12-28T12:03:03.571067+00:00 | 20261228-cn-daily | reporter | daily_research | deepseek-flash | llm | 2163 | 1038 | 0.0006 |
| 2026-12-28T12:03:03.571067+00:00 | 20261228-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
| 2026-12-29T10:02:50.403560+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 1231 | 1095 | 0.0005 |
| 2026-12-29T10:02:51.749685+00:00 | 20261229-cn-daily | macro | daily_research | deepseek-flash | llm | 1004 | 708 | 0.0003 |
| 2026-12-29T10:02:51.836296+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 1061 | 898 | 0.0004 |
| 2026-12-29T10:02:53.693126+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 1110 | 1151 | 0.0005 |
| 2026-12-29T10:02:54.037145+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 1218 | 1265 | 0.0005 |
| 2026-12-29T10:02:54.118714+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 1001 | 1225 | 0.0005 |
| 2026-12-29T10:02:55.437060+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 2361 | 1146 | 0.0007 |
| 2026-12-29T10:02:55.859918+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 2188 | 889 | 0.0006 |
| 2026-12-29T10:02:56.074913+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 2251 | 1021 | 0.0006 |
| 2026-12-29T10:02:56.788223+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 2150 | 1032 | 0.0006 |
| 2026-12-29T10:02:59.574027+00:00 | 20261229-cn-daily | industry | daily_research | deepseek-flash | llm | 2361 | 1236 | 0.0007 |
| 2026-12-29T10:03:02.923927+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 1056 | 0.0005 |
| 2026-12-29T10:03:03.776406+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 844 | 0.0004 |
| 2026-12-29T10:03:04.628733+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1183 | 994 | 0.0004 |
| 2026-12-29T10:03:05.269364+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1183 | 1162 | 0.0005 |
| 2026-12-29T10:03:06.643934+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2188 | 1024 | 0.0006 |
| 2026-12-29T10:03:08.093778+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2206 | 953 | 0.0006 |
| 2026-12-29T10:03:09.586019+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1969 | 906 | 0.0005 |
| 2026-12-29T10:03:09.781939+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2185 | 1034 | 0.0006 |
| 2026-12-29T10:03:09.935633+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1212 | 0.0005 |
| 2026-12-29T10:03:12.650451+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1016 | 0.0005 |
| 2026-12-29T10:03:13.726605+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 847 | 0.0004 |
| 2026-12-29T10:03:14.541545+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2012 | 922 | 0.0005 |
| 2026-12-29T10:03:16.147012+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2191 | 972 | 0.0006 |
| 2026-12-29T10:03:16.225089+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1595 | 0.0006 |
| 2026-12-29T10:03:17.648337+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1068 | 0.0005 |
| 2026-12-29T10:03:17.737536+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2204 | 1043 | 0.0006 |
| 2026-12-29T10:03:21.057534+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2009 | 1044 | 0.0006 |
| 2026-12-29T10:03:21.997852+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1183 | 0.0005 |
| 2026-12-29T10:03:22.758866+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 996 | 0.0004 |
| 2026-12-29T10:03:23.477358+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2320 | 1210 | 0.0007 |
| 2026-12-29T10:03:24.961207+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 806 | 0.0004 |
| 2026-12-29T10:03:25.421103+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2201 | 1036 | 0.0006 |
| 2026-12-29T10:03:25.500384+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 785 | 0.0004 |
| 2026-12-29T10:03:26.405769+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1975 | 965 | 0.0005 |
| 2026-12-29T10:03:27.556431+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2184 | 910 | 0.0006 |
| 2026-12-29T10:03:28.420308+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 769 | 0.0004 |
| 2026-12-29T10:03:29.893319+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 897 | 0.0004 |
| 2026-12-29T10:03:30.289887+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2172 | 1007 | 0.0006 |
| 2026-12-29T10:03:31.430082+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2277 | 961 | 0.0006 |
| 2026-12-29T10:03:34.434858+00:00 | 20261229-cn-daily | stock | daily_research | deepseek-flash | llm | 2196 | 1012 | 0.0006 |
| 2026-12-29T10:03:38.376360+00:00 | 20261229-cn-daily | chief | daily_research | deepseek-flash | llm | 3286 | 573 | 0.0006 |
| 2026-12-29T10:03:41.532959+00:00 | 20261229-cn-daily | chief | daily_research | deepseek-flash | llm | 4187 | 589 | 0.0008 |
| 2026-12-29T10:03:49.791678+00:00 | 20261229-cn-daily | reporter | daily_research | deepseek-flash | llm | 2293 | 1691 | 0.0008 |
| 2026-12-30T10:01:20.694201+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 1064 | 901 | 0.0004 |
| 2026-12-30T10:01:20.981157+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 1229 | 1089 | 0.0005 |
| 2026-12-30T10:01:21.362149+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 1214 | 1196 | 0.0005 |
| 2026-12-30T10:01:21.571296+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 1110 | 1060 | 0.0005 |
| 2026-12-30T10:01:21.808367+00:00 | 20261230-cn-daily | macro | daily_research | deepseek-flash | llm | 1004 | 755 | 0.0004 |
| 2026-12-30T10:01:22.477531+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 2189 | 892 | 0.0006 |
| 2026-12-30T10:01:23.582017+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 2357 | 1210 | 0.0007 |
| 2026-12-30T10:01:23.595970+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 1005 | 972 | 0.0004 |
| 2026-12-30T10:01:23.728207+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 2269 | 1164 | 0.0006 |
| 2026-12-30T10:01:25.243766+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 2359 | 1084 | 0.0006 |
| 2026-12-30T10:01:27.218406+00:00 | 20261230-cn-daily | industry | daily_research | deepseek-flash | llm | 2147 | 961 | 0.0006 |
| 2026-12-30T10:01:29.170335+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 784 | 0.0004 |
| 2026-12-30T10:01:29.738240+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1183 | 1269 | 0.0005 |
| 2026-12-30T10:01:30.747097+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1183 | 1479 | 0.0006 |
| 2026-12-30T10:01:30.986382+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2169 | 916 | 0.0006 |
| 2026-12-30T10:01:31.112876+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 957 | 0.0004 |
| 2026-12-30T10:01:32.919980+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2202 | 1035 | 0.0006 |
| 2026-12-30T10:01:33.016386+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1970 | 924 | 0.0005 |
| 2026-12-30T10:01:34.086313+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 1449 | 0.0006 |
| 2026-12-30T10:01:34.261888+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1997 | 851 | 0.0005 |
| 2026-12-30T10:01:35.980331+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 1455 | 0.0006 |
| 2026-12-30T10:01:36.853740+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2002 | 1140 | 0.0006 |
| 2026-12-30T10:01:37.792456+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1015 | 0.0005 |
| 2026-12-30T10:01:37.958717+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 809 | 0.0004 |
| 2026-12-30T10:01:39.174811+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 1178 | 0.0005 |
| 2026-12-30T10:01:39.649740+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2170 | 913 | 0.0006 |
| 2026-12-30T10:01:39.722719+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2205 | 1048 | 0.0006 |
| 2026-12-30T10:01:40.369254+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2010 | 1008 | 0.0006 |
| 2026-12-30T10:01:41.097465+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1974 | 916 | 0.0005 |
| 2026-12-30T10:01:41.803234+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 938 | 0.0004 |
| 2026-12-30T10:01:43.509347+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 1504 | 0.0006 |
| 2026-12-30T10:01:43.955973+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2193 | 1052 | 0.0006 |
| 2026-12-30T10:01:44.000895+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1055 | 0.0005 |
| 2026-12-30T10:01:44.076753+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1344 | 0.0005 |
| 2026-12-30T10:01:45.422576+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2002 | 969 | 0.0006 |
| 2026-12-30T10:01:45.838536+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 844 | 0.0004 |
| 2026-12-30T10:01:46.582278+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2318 | 1167 | 0.0007 |
| 2026-12-30T10:01:47.832872+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 1326 | 0.0005 |
| 2026-12-30T10:01:47.892640+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2192 | 961 | 0.0006 |
| 2026-12-30T10:01:47.932820+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2011 | 952 | 0.0005 |
| 2026-12-30T10:01:49.873004+00:00 | 20261230-cn-daily | stock | daily_research | deepseek-flash | llm | 2010 | 981 | 0.0006 |
| 2026-12-30T10:01:51.295075+00:00 | 20261230-cn-daily | chief | daily_research | deepseek-flash | llm | 3352 | 430 | 0.0006 |
| 2026-12-30T10:01:58.145921+00:00 | 20261230-cn-daily | reporter | daily_research | deepseek-flash | llm | 2288 | 1635 | 0.0008 |
| 2026-12-31T10:02:48.341453+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 1109 | 821 | 0.0004 |
| 2026-12-31T10:02:48.409971+00:00 | 20261231-cn-daily | macro | daily_research | deepseek-flash | llm | 1004 | 708 | 0.0003 |
| 2026-12-31T10:02:48.690423+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 1005 | 937 | 0.0004 |
| 2026-12-31T10:02:48.822050+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 1222 | 1105 | 0.0005 |
| 2026-12-31T10:02:48.845049+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 1000 | 849 | 0.0004 |
| 2026-12-31T10:02:49.204945+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 1230 | 1145 | 0.0005 |
| 2026-12-31T10:02:50.021943+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 2234 | 946 | 0.0006 |
| 2026-12-31T10:02:50.520665+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 2141 | 923 | 0.0006 |
| 2026-12-31T10:02:50.755126+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 2134 | 840 | 0.0005 |
| 2026-12-31T10:02:51.256587+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 2358 | 1096 | 0.0006 |
| 2026-12-31T10:02:51.833295+00:00 | 20261231-cn-daily | industry | daily_research | deepseek-flash | llm | 2375 | 1191 | 0.0007 |
| 2026-12-31T10:02:53.529392+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1183 | 780 | 0.0004 |
| 2026-12-31T10:02:54.796896+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1381 | 0.0006 |
| 2026-12-31T10:02:55.116466+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1183 | 1182 | 0.0005 |
| 2026-12-31T10:02:55.361792+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1183 | 1489 | 0.0006 |
| 2026-12-31T10:02:56.299531+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2165 | 1166 | 0.0006 |
| 2026-12-31T10:02:56.947230+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1969 | 911 | 0.0005 |
| 2026-12-31T10:02:57.142647+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1998 | 927 | 0.0005 |
| 2026-12-31T10:02:57.619952+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2013 | 1169 | 0.0006 |
| 2026-12-31T10:02:57.800321+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 785 | 0.0004 |
| 2026-12-31T10:02:59.006336+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 913 | 0.0004 |
| 2026-12-31T10:02:59.758871+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 1179 | 0.0005 |
| 2026-12-31T10:02:59.872052+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2172 | 957 | 0.0006 |
| 2026-12-31T10:03:00.990924+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1545 | 0.0006 |
| 2026-12-31T10:03:01.201367+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2202 | 1038 | 0.0006 |
| 2026-12-31T10:03:01.633840+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1974 | 910 | 0.0005 |
| 2026-12-31T10:03:02.760945+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1032 | 0.0005 |
| 2026-12-31T10:03:03.242401+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2004 | 1017 | 0.0006 |
| 2026-12-31T10:03:03.318887+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1186 | 853 | 0.0004 |
| 2026-12-31T10:03:03.390238+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 871 | 0.0004 |
| 2026-12-31T10:03:05.172617+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2212 | 1064 | 0.0006 |
| 2026-12-31T10:03:05.513607+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2193 | 967 | 0.0006 |
| 2026-12-31T10:03:06.023633+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2200 | 998 | 0.0006 |
| 2026-12-31T10:03:06.803000+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1453 | 0.0006 |
| 2026-12-31T10:03:07.329831+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1187 | 924 | 0.0004 |
| 2026-12-31T10:03:08.095742+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 885 | 0.0004 |
| 2026-12-31T10:03:09.136683+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1188 | 1382 | 0.0006 |
| 2026-12-31T10:03:09.560745+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 2170 | 923 | 0.0006 |
| 2026-12-31T10:03:11.724502+00:00 | 20261231-cn-daily | stock | daily_research | deepseek-flash | llm | 1975 | 978 | 0.0006 |
| 2026-12-31T10:03:13.655771+00:00 | 20261231-cn-daily | chief | daily_research | deepseek-flash | llm | 3322 | 540 | 0.0006 |
| 2026-12-31T10:03:14.992439+00:00 | 20261231-cn-daily | chief | daily_research | deepseek-flash | llm | 4077 | 536 | 0.0007 |
| 2026-12-31T10:03:19.459097+00:00 | 20261231-cn-daily | reporter | daily_research | deepseek-flash | llm | 2285 | 1923 | 0.0009 |
| 2026-12-31T10:03:19.459097+00:00 | 20261231-cn-daily | reporter | daily_research | deterministic | llm_schema_fail | 0 | 0 | 0.0000 |
