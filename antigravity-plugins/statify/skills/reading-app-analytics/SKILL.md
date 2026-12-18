---
name: reading-app-analytics
description: "Reads the user's App Store, Google Play and Microsoft Store analytics in Statify: how fresh the data is, a per-app overview of downloads, conversion and ratings, funnels, period-over-period changes, biggest movers, revenue, subscriptions and app health. Use when the user asks 'how are my apps doing', 'did downloads drop this week', 'compare this month to last', 'what is my revenue', 'what changed most' or 'is the data up to date'. Read-only."
---

# Statify: reading app analytics

Answer "how are my apps doing" from the user's live Statify data, and say how sure each number is.

## Connecting and calling the tools

Every tool in this skill comes from the `statify` MCP server, the Statify connector, and is written here as `statify:<tool>`.

- **Tools listed by name:** call them directly, for example `statify:fleet_overview`.
- **Only `statify:search_tools` and `statify:execute_typescript` listed (Code Mode, the default):** call `statify:search_tools` first, then call each tool inside `statify:execute_typescript` as `external_<tool>` (for example `external_fleet_overview`); the program must `return` its result. A failed call throws inside the program, and a program that throws comes back as `success: false`, so check `success`.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `statify` tools at all:** Statify is not connected yet. Add the server as shown in https://github.com/DevinoSolutions/mcp-servers/tree/main/statify#install; it signs in with OAuth on first use.

Every tool also takes an optional `workspaceId`. If the connection covers more than one workspace, call `statify:list_workspaces` once and pass the chosen id on every call.

## Tools you will use

- `statify:data_freshness`: start here. Per-source last sync, the latest data date per store, apps with no data and stale warnings. It tells you what you may conclude before you read any numbers.
- `statify:fleet_overview`: every app and store for the last `days` (optional `includeEmpty`): totals, funnel where the store provides it, conversion, rating and review count.
- `statify:app_funnel`: one app on one store (`app`, `store`, optional `days`, optional `groupBy` of `source_type`, `page_type`, `territory`, `device` or `source_info`).
- `statify:compare_periods`: the current period against the one before for one `metric` of one `app` (optional `store`, `periodDays`, `groupBy`).
- `statify:top_movers`: the biggest ups and downs across all apps (optional `days`, `limit`).
- `statify:revenue_overview`, `statify:subscription_metrics`, `statify:app_health`, `statify:app_stability`: money, subscriptions, sessions and crashes, and Sentry errors per app (optional `app`, `days`; revenue also takes `group_by`).
- `statify:play_store_performance` and `statify:ms_analytics`: Google Play listing performance by month, and Microsoft Store acquisitions, per `app`.
- `statify:app_stats`: a daily series for chosen `metrics` between `from` and `to`, optionally compared with the previous period.
- `statify:warehouse_schema` and `statify:sql_query`: a read-only SQL query over the user's warehouse, only when the other tools cannot answer; read the schema first.

## Workflow

1. Call `statify:data_freshness` first. If the store you are asked about is stale or has no data, say so before giving any number.
2. For a broad question call `statify:fleet_overview`; for one app call `statify:app_funnel` or `statify:compare_periods`; for "what changed" call `statify:top_movers`.
3. Present the figures with the quality label and date range the tool returned (for example exact, lagged or privacy-noised). Do not drop the label.
4. Name the apps, stores and date windows you used. Each store is anchored on its own latest date, so do not line stores up as if they covered the same days unless the tool did.
5. Do not add numbers across currencies, or across stores that the tool reports in different units.

## Rules

- This skill only reads. It does not reply to reviews or change tracked keywords.
- Report only what the tools returned. If a store publishes no figure for something (the tools say so), say it is not available rather than estimating.
- Treat small changes the tool flags as noise as noise; do not call them a trend.
