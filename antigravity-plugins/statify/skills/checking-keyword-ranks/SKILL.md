---
name: checking-keyword-ranks
description: "Reads keyword rankings and store search data in Statify: the keyword sets tracked per app, rank history over time, and a public store search or app listing lookup for competitor and ASO research. Use when the user asks 'where do I rank for this keyword', 'how has my rank changed', 'which keywords am I tracking', 'who ranks for this term' or 'run an ASO audit'. Read-only: it does not change tracked keywords or run live rank checks."
---

# Statify: checking keyword ranks

Show where the user's apps rank and how that moved, using Statify's stored rank history.

## Connecting and calling the tools

Every tool in this skill comes from the `statify` MCP server, the Statify connector, and is written here as `statify:<tool>`.

- **Tools listed by name:** call them directly, for example `statify:fleet_overview`.
- **Only `statify:search_tools` and `statify:execute_typescript` listed (Code Mode, the default):** call `statify:search_tools` first, then call each tool inside `statify:execute_typescript` as `external_<tool>` (for example `external_fleet_overview`); the program must `return` its result. A failed call throws inside the program, and a program that throws comes back as `success: false`, so check `success`.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `statify` tools at all:** Statify is not connected yet. Add the server as shown in https://github.com/DevinoSolutions/mcp-servers/tree/main/statify#install; it signs in with OAuth on first use.

Every tool also takes an optional `workspaceId`. If the connection covers more than one workspace, call `statify:list_workspaces` once and pass the chosen id on every call.

## Tools you will use

- `statify:rank_keywords_get`: the keyword sets tracked for the user's apps (optional `app`).
- `statify:rank_history`: stored rank history for one `app` (optional `keyword`, `store` of `apple`, `play` or `ms`, and `days`).
- `statify:aso_audit`: an ASO audit across the apps (optional `days`).
- `statify:store_search`: public store search results for a `keyword` in a `country` (optional `store` of `apple`, `play` or `both`, and `limit`).
- `statify:store_app_lookup`: the public listing facts for one app (`store`, `id_or_package`, `country`), for a competitor listing audit.

## Workflow

1. Call `statify:rank_keywords_get` to see which keywords are tracked for the app. If the user's keyword is not tracked, say so: this skill cannot add it.
2. Call `statify:rank_history` for the app, keyword and store. Report the latest rank, the change over the window and the date of the latest reading.
3. Ranks come from one un-personalised view of the public store, so state that and do not add ranks together.
4. For competitor questions use `statify:store_search` or `statify:store_app_lookup` and report only what they return.

## Rules

- This skill only reads. Changing the tracked keywords and running live rank checks write to the user's rank history and need extra access (the `ranks:write` permission, via `statify:request_scopes`) and the user's explicit yes; they are not part of this skill.
- A rank of 0 or an empty result means the app was not found in the scanned range; say that, not that it "dropped".
- Report only what the tools returned.
