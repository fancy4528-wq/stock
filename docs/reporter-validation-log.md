# Reporter validation log

Append-only schema validation outcomes (Gate 1 fail-rate evidence).

| UTC | run_id | as_of | agent | mode | ok | error_type | detail |
|---|---|---|---|---|---|---|---|
| 2026-09-12T09:34:10.117767+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-09-13T05:13:26.093696+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-09-13T05:13:55.831922+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-09-13T05:14:55.315786+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-09-13T05:25:19.556067+00:00 | 20260904-cn-daily | 2026-09-04 | reporter | deterministic | true |  |  |
| 2026-09-13T05:25:21.810047+00:00 | 20260904-cn-daily | 2026-09-04 | reporter | deterministic | true |  |  |
| 2026-09-14T14:40:31.715573+00:00 | 20260914-cn-daily | 2026-09-14 | reporter | deterministic | true |  |  |
| 2026-09-14T14:46:07.104581+00:00 | 20260914-cn-daily | 2026-09-14 | reporter | deterministic | true |  |  |
| 2026-09-15T10:15:58.380617+00:00 | 20260915-cn-daily | 2026-09-15 | reporter | deterministic | true |  |  |
| 2026-09-16T10:18:42.081783+00:00 | 20260916-cn-daily | 2026-09-16 | reporter | deterministic | true |  |  |
| 2026-09-17T10:18:36.067385+00:00 | 20260917-cn-daily | 2026-09-17 | reporter | deterministic | true |  |  |
| 2026-09-18T10:18:45.328317+00:00 | 20260918-cn-daily | 2026-09-18 | reporter | deterministic | true |  |  |
| 2026-09-20T07:02:23.602625+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-09-21T10:26:08.710598+00:00 | 20260921-cn-daily | 2026-09-21 | reporter | deterministic | true |  |  |
| 2026-09-22T11:28:44.952524+00:00 | 20260922-cn-daily | 2026-09-22 | reporter | deterministic | true |  |  |
| 2026-09-23T10:16:42.356557+00:00 | 20260923-cn-daily | 2026-09-23 | reporter | deterministic | true |  |  |
| 2026-09-24T10:19:20.531613+00:00 | 20260924-cn-daily | 2026-09-24 | reporter | deterministic | true |  |  |
| 2026-09-28T10:18:56.888516+00:00 | 20260928-cn-daily | 2026-09-28 | reporter | deterministic | true |  |  |
| 2026-09-29T11:40:05.339505+00:00 | 20260929-cn-daily | 2026-09-29 | reporter | deterministic | true |  |  |
| 2026-09-30T10:07:17.696507+00:00 | 20260930-cn-daily | 2026-09-30 | reporter | deterministic | true |  |  |
| 2026-09-30T10:13:07.336493+00:00 | 20260930-cn-daily | 2026-09-30 | reporter | deterministic | true |  |  |
| 2026-10-12T11:51:23.627899+00:00 | 20261012-cn-daily | 2026-10-12 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport sector_summary   String should have at most 400 characters [type=string_too_long, in |
| 2026-10-12T11:51:23.628905+00:00 | 20261012-cn-daily | 2026-10-12 | reporter | deterministic | true |  |  |
| 2026-10-13T10:01:34.471962+00:00 | 20261013-cn-daily | 2026-10-13 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport sector_summary   String should have at most 400 characters [type=string_too_long, in |
| 2026-10-13T10:01:34.471962+00:00 | 20261013-cn-daily | 2026-10-13 | reporter | deterministic | true |  |  |
| 2026-10-14T14:17:23.100980+00:00 | 20261014-cn-daily | 2026-10-14 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport sector_summary   String should have at most 400 characters [type=string_too_long, in |
| 2026-10-14T14:17:23.100980+00:00 | 20261014-cn-daily | 2026-10-14 | reporter | deterministic | true |  |  |
| 2026-10-15T10:01:30.811682+00:00 | 20261015-cn-daily | 2026-10-15 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-15T10:01:30.815682+00:00 | 20261015-cn-daily | 2026-10-15 | reporter | deterministic | true |  |  |
| 2026-10-15T14:07:58.094157+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-10-15T14:07:58.094157+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-10-15T14:13:11.118162+00:00 | 20261015-cn-daily | 2026-10-15 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-15T14:13:11.119155+00:00 | 20261015-cn-daily | 2026-10-15 | reporter | deterministic | true |  |  |
| 2026-10-16T10:02:25.320260+00:00 | 20261016-cn-daily | 2026-10-16 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport sector_summary   String should have at most 400 characters [type=string_too_long, in |
| 2026-10-16T10:02:25.320260+00:00 | 20261016-cn-daily | 2026-10-16 | reporter | deterministic | true |  |  |
| 2026-10-19T10:03:01.350882+00:00 | 20261019-cn-daily | 2026-10-19 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-19T10:03:01.351880+00:00 | 20261019-cn-daily | 2026-10-19 | reporter | deterministic | true |  |  |
| 2026-10-20T10:02:27.897193+00:00 | 20261020-cn-daily | 2026-10-20 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-20T10:02:27.900205+00:00 | 20261020-cn-daily | 2026-10-20 | reporter | deterministic | true |  |  |
| 2026-10-21T10:01:31.357317+00:00 | 20261021-cn-daily | 2026-10-21 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-21T10:01:31.359894+00:00 | 20261021-cn-daily | 2026-10-21 | reporter | deterministic | true |  |  |
| 2026-10-26T12:47:06.111484+00:00 | 20261022-cn-daily | 2026-10-22 | reporter | llm | false | SchemaValidationError | 9 validation errors for DailyReport sector_summary   String should have at most 400 characters [type=string_too_long, in |
| 2026-10-26T12:47:06.112484+00:00 | 20261022-cn-daily | 2026-10-22 | reporter | deterministic | true |  |  |
| 2026-10-26T12:47:18.316872+00:00 | 20261023-cn-daily | 2026-10-23 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-26T12:47:18.316872+00:00 | 20261023-cn-daily | 2026-10-23 | reporter | deterministic | true |  |  |
| 2026-10-26T12:47:28.777152+00:00 | 20261026-cn-daily | 2026-10-26 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-26T12:47:28.777152+00:00 | 20261026-cn-daily | 2026-10-26 | reporter | deterministic | true |  |  |
| 2026-10-27T10:03:09.244400+00:00 | 20261027-cn-daily | 2026-10-27 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-27T10:03:09.244400+00:00 | 20261027-cn-daily | 2026-10-27 | reporter | deterministic | true |  |  |
| 2026-10-27T13:01:36.072661+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-10-27T13:01:36.073660+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-10-27T13:02:09.362724+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-10-27T13:02:09.362724+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-10-27T13:21:54.330569+00:00 | 20261027-cn-daily | 2026-10-27 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-27T13:21:54.330569+00:00 | 20261027-cn-daily | 2026-10-27 | reporter | deterministic | true |  |  |
| 2026-10-28T10:01:50.495972+00:00 | 20261028-cn-daily | 2026-10-28 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-28T10:01:50.496953+00:00 | 20261028-cn-daily | 2026-10-28 | reporter | deterministic | true |  |  |
| 2026-10-29T10:05:08.390213+00:00 | 20261029-cn-daily | 2026-10-29 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-29T10:05:08.391212+00:00 | 20261029-cn-daily | 2026-10-29 | reporter | deterministic | true |  |  |
| 2026-10-30T10:02:07.955358+00:00 | 20261030-cn-daily | 2026-10-30 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-10-30T10:02:07.955951+00:00 | 20261030-cn-daily | 2026-10-30 | reporter | deterministic | true |  |  |
| 2026-11-01T05:46:06.418957+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T05:46:06.419958+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T05:49:02.072060+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T05:49:02.072060+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T06:10:00.588195+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T06:10:00.588195+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T06:46:17.781793+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T06:46:17.781793+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T06:51:58.007132+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T06:51:58.007132+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T07:31:31.174069+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T07:31:31.174069+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T07:32:49.362977+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T07:32:49.362977+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T07:33:54.156632+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T07:33:54.160631+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-01T07:54:59.124943+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport factor_summary   String should have at most 300 characters [type=string_too_long, in |
| 2026-11-01T07:54:59.124943+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-11-02T10:02:06.636398+00:00 | 20261102-cn-daily | 2026-11-02 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport sector_summary   String should have at most 400 characters [type=string_too_long, in |
| 2026-11-02T10:02:06.638397+00:00 | 20261102-cn-daily | 2026-11-02 | reporter | deterministic | true |  |  |
| 2026-11-03T10:02:17.324751+00:00 | 20261103-cn-daily | 2026-11-03 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-03T10:02:17.324751+00:00 | 20261103-cn-daily | 2026-11-03 | reporter | deterministic | true |  |  |
| 2026-11-04T10:03:56.462794+00:00 | 20261104-cn-daily | 2026-11-04 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-04T10:03:56.463797+00:00 | 20261104-cn-daily | 2026-11-04 | reporter | deterministic | true |  |  |
| 2026-11-05T10:02:11.478243+00:00 | 20261105-cn-daily | 2026-11-05 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-05T10:02:11.479246+00:00 | 20261105-cn-daily | 2026-11-05 | reporter | deterministic | true |  |  |
| 2026-11-06T10:02:45.883335+00:00 | 20261106-cn-daily | 2026-11-06 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-06T10:02:45.884335+00:00 | 20261106-cn-daily | 2026-11-06 | reporter | deterministic | true |  |  |
| 2026-11-11T10:44:57.371408+00:00 | 20261109-cn-daily | 2026-11-09 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-11T10:44:57.371408+00:00 | 20261109-cn-daily | 2026-11-09 | reporter | deterministic | true |  |  |
| 2026-11-11T10:48:32.034800+00:00 | 20261110-cn-daily | 2026-11-10 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-11T10:48:32.034800+00:00 | 20261110-cn-daily | 2026-11-10 | reporter | deterministic | true |  |  |
| 2026-11-11T10:52:04.834728+00:00 | 20261111-cn-daily | 2026-11-11 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-11T10:52:04.835721+00:00 | 20261111-cn-daily | 2026-11-11 | reporter | deterministic | true |  |  |
| 2026-11-14T01:42:24.338596+00:00 | 20261112-cn-daily | 2026-11-12 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-14T01:42:24.338596+00:00 | 20261112-cn-daily | 2026-11-12 | reporter | deterministic | true |  |  |
| 2026-11-14T01:43:24.059930+00:00 | 20261113-cn-daily | 2026-11-13 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-14T01:43:24.060931+00:00 | 20261113-cn-daily | 2026-11-13 | reporter | deterministic | true |  |  |
| 2026-11-16T10:02:56.516721+00:00 | 20261116-cn-daily | 2026-11-16 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-16T10:02:56.520897+00:00 | 20261116-cn-daily | 2026-11-16 | reporter | deterministic | true |  |  |
| 2026-11-17T10:05:19.577241+00:00 | 20261117-cn-daily | 2026-11-17 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-17T10:05:19.578240+00:00 | 20261117-cn-daily | 2026-11-17 | reporter | deterministic | true |  |  |
| 2026-11-18T10:02:11.918470+00:00 | 20261118-cn-daily | 2026-11-18 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-18T10:02:11.920794+00:00 | 20261118-cn-daily | 2026-11-18 | reporter | deterministic | true |  |  |
| 2026-11-19T10:03:46.305989+00:00 | 20261119-cn-daily | 2026-11-19 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-19T10:03:46.305989+00:00 | 20261119-cn-daily | 2026-11-19 | reporter | deterministic | true |  |  |
| 2026-11-20T10:01:54.536588+00:00 | 20261120-cn-daily | 2026-11-20 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-20T10:01:54.538510+00:00 | 20261120-cn-daily | 2026-11-20 | reporter | deterministic | true |  |  |
| 2026-11-24T10:01:59.680705+00:00 | 20261124-cn-daily | 2026-11-24 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-24T10:01:59.680705+00:00 | 20261124-cn-daily | 2026-11-24 | reporter | deterministic | true |  |  |
| 2026-11-24T13:53:56.459718+00:00 | 20261123-cn-daily | 2026-11-23 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-24T13:53:56.460725+00:00 | 20261123-cn-daily | 2026-11-23 | reporter | deterministic | true |  |  |
| 2026-11-24T14:03:25.245581+00:00 | 20261124-cn-daily | 2026-11-24 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-24T14:03:25.246587+00:00 | 20261124-cn-daily | 2026-11-24 | reporter | deterministic | true |  |  |
| 2026-11-28T01:00:33.556427+00:00 | 20261125-cn-daily | 2026-11-25 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-28T01:00:33.557427+00:00 | 20261125-cn-daily | 2026-11-25 | reporter | deterministic | true |  |  |
| 2026-11-28T01:01:31.778678+00:00 | 20261126-cn-daily | 2026-11-26 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-28T01:01:31.779892+00:00 | 20261126-cn-daily | 2026-11-26 | reporter | deterministic | true |  |  |
| 2026-11-28T01:02:46.919004+00:00 | 20261127-cn-daily | 2026-11-27 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-28T01:02:46.920148+00:00 | 20261127-cn-daily | 2026-11-27 | reporter | deterministic | true |  |  |
| 2026-11-28T01:07:28.320323+00:00 | 20261127-cn-daily | 2026-11-27 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-28T01:07:28.321435+00:00 | 20261127-cn-daily | 2026-11-27 | reporter | deterministic | true |  |  |
| 2026-11-30T11:28:47.879678+00:00 | 20261130-cn-daily | 2026-11-30 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-11-30T11:28:47.879678+00:00 | 20261130-cn-daily | 2026-11-30 | reporter | deterministic | true |  |  |
| 2026-12-01T10:02:17.091054+00:00 | 20261201-cn-daily | 2026-12-01 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-01T10:02:17.091054+00:00 | 20261201-cn-daily | 2026-12-01 | reporter | deterministic | true |  |  |
| 2026-12-02T10:05:02.621989+00:00 | 20261202-cn-daily | 2026-12-02 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-02T10:05:02.621989+00:00 | 20261202-cn-daily | 2026-12-02 | reporter | deterministic | true |  |  |
| 2026-12-03T10:03:35.669216+00:00 | 20261203-cn-daily | 2026-12-03 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-03T10:03:35.669216+00:00 | 20261203-cn-daily | 2026-12-03 | reporter | deterministic | true |  |  |
| 2026-12-05T05:52:33.546644+00:00 | 20261204-cn-daily | 2026-12-04 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-05T05:52:33.546644+00:00 | 20261204-cn-daily | 2026-12-04 | reporter | deterministic | true |  |  |
| 2026-12-07T10:52:53.765955+00:00 | 20261207-cn-daily | 2026-12-07 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-07T10:52:53.765955+00:00 | 20261207-cn-daily | 2026-12-07 | reporter | deterministic | true |  |  |
| 2026-12-08T10:12:10.462480+00:00 | 20261208-cn-daily | 2026-12-08 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-08T10:12:10.462480+00:00 | 20261208-cn-daily | 2026-12-08 | reporter | deterministic | true |  |  |
| 2026-12-09T10:56:54.463289+00:00 | 20261209-cn-daily | 2026-12-09 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-09T10:56:54.468817+00:00 | 20261209-cn-daily | 2026-12-09 | reporter | deterministic | true |  |  |
| 2026-12-10T10:01:34.670813+00:00 | 20261210-cn-daily | 2026-12-10 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-10T10:01:34.670813+00:00 | 20261210-cn-daily | 2026-12-10 | reporter | deterministic | true |  |  |
| 2026-12-12T03:50:52.102746+00:00 | 20261211-cn-daily | 2026-12-11 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-12T03:50:52.102746+00:00 | 20261211-cn-daily | 2026-12-11 | reporter | deterministic | true |  |  |
| 2026-12-14T10:02:18.524202+00:00 | 20261214-cn-daily | 2026-12-14 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-14T10:02:18.526208+00:00 | 20261214-cn-daily | 2026-12-14 | reporter | deterministic | true |  |  |
| 2026-12-15T10:04:35.372385+00:00 | 20261215-cn-daily | 2026-12-15 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-15T10:04:35.373383+00:00 | 20261215-cn-daily | 2026-12-15 | reporter | deterministic | true |  |  |
| 2026-12-16T10:01:47.740701+00:00 | 20261216-cn-daily | 2026-12-16 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport sector_summary   String should have at most 400 characters [type=string_too_long, in |
| 2026-12-16T10:01:47.740701+00:00 | 20261216-cn-daily | 2026-12-16 | reporter | deterministic | true |  |  |
| 2026-12-17T10:03:46.765213+00:00 | 20261217-cn-daily | 2026-12-17 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-17T10:03:46.766213+00:00 | 20261217-cn-daily | 2026-12-17 | reporter | deterministic | true |  |  |
| 2026-12-18T10:23:45.860940+00:00 | 20261218-cn-daily | 2026-12-18 | reporter | llm | false | SchemaValidationError | 7 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-18T10:23:45.860940+00:00 | 20261218-cn-daily | 2026-12-18 | reporter | deterministic | true |  |  |
| 2026-12-20T02:28:50.729175+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-20T02:28:50.729175+00:00 | 20260901-cn-daily | 2026-09-01 | reporter | deterministic | true |  |  |
| 2026-12-21T10:02:21.078559+00:00 | 20261221-cn-daily | 2026-12-21 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-21T10:02:21.079093+00:00 | 20261221-cn-daily | 2026-12-21 | reporter | deterministic | true |  |  |
| 2026-12-22T10:02:50.810336+00:00 | 20261222-cn-daily | 2026-12-22 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-22T10:02:50.810336+00:00 | 20261222-cn-daily | 2026-12-22 | reporter | deterministic | true |  |  |
| 2026-12-23T10:03:15.577013+00:00 | 20261223-cn-daily | 2026-12-23 | reporter | llm | false | SchemaValidationError | 8 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-23T10:03:15.593028+00:00 | 20261223-cn-daily | 2026-12-23 | reporter | deterministic | true |  |  |
| 2026-12-24T10:03:31.271706+00:00 | 20261224-cn-daily | 2026-12-24 | reporter | llm | false | SchemaValidationError | 6 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-24T10:03:31.281587+00:00 | 20261224-cn-daily | 2026-12-24 | reporter | deterministic | true |  |  |
| 2026-12-25T10:02:20.418472+00:00 | 20261225-cn-daily | 2026-12-25 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-25T10:02:20.418472+00:00 | 20261225-cn-daily | 2026-12-25 | reporter | deterministic | true |  |  |
| 2026-12-28T12:03:03.571067+00:00 | 20261228-cn-daily | 2026-12-28 | reporter | llm | false | SchemaValidationError | 5 validation errors for DailyReport notable_observations.0.statement   Field required [type=missing, input_value={'metri |
| 2026-12-28T12:03:03.571067+00:00 | 20261228-cn-daily | 2026-12-28 | reporter | deterministic | true |  |  |
| 2026-12-29T10:03:49.791678+00:00 | 20261229-cn-daily | 2026-12-29 | reporter | llm | true |  |  |
| 2026-12-30T10:01:58.145921+00:00 | 20261230-cn-daily | 2026-12-30 | reporter | llm | true |  |  |
| 2026-12-31T10:03:19.459097+00:00 | 20261231-cn-daily | 2026-12-31 | reporter | llm | false | SchemaValidationError | 1 validation error for DailyReport evidence.3.excerpt   String should have at most 400 characters [type=string_too_long, |
| 2026-12-31T10:03:19.459097+00:00 | 20261231-cn-daily | 2026-12-31 | reporter | deterministic | true |  |  |
