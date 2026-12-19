---
name: reviewing-app-feedback
description: "Reads the user's store reviews in Statify: a digest of ratings and recurring complaints, reviews still waiting for a developer reply, a per-app inbox, and the newest reviews on the App Store, Google Play and Microsoft Store. Use when the user asks 'what are people saying about my app', 'show unanswered one-star reviews', 'what do users complain about', 'any new reviews today' or 'summarize this month's reviews'. Read-only: it does not post replies."
---

# Statify: reviewing app feedback

Turn the user's store reviews into a short, honest summary, and point to the ones that still need an answer.

## Connecting and calling the tools

Every tool in this skill comes from the `statify` MCP server, the Statify connector, and is written here as `statify:<tool>`.

- **Tools listed by name:** call them directly, for example `statify:reviews_digest`.
- **Only `statify:search_tools` and `statify:execute_typescript` listed (Code Mode, the default):** call `statify:search_tools` first, then call each tool inside `statify:execute_typescript` as `external_<tool>` (for example `external_reviews_digest`); the program must `return` its result. A failed call throws inside the program, and a program that throws comes back as `success: false`, so check `success`.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `statify` tools at all:** Statify is not connected yet. Install the Statify plugin for Copilot CLI, which adds the server; it signs in with OAuth on first use (run `/mcp auth statify` to sign in again).

Every tool also takes an optional `workspaceId`. If the connection covers more than one workspace, call `statify:list_workspaces` once and pass the chosen id on every call.

## Tools you will use

- `statify:reviews_digest`: counts by rating, the average, how many are unanswered, recurring words and phrases, and the most recent low-rated reviews (optional `app`, `store`, `days`, `minRating`, `maxRating`).
- `statify:reviews_unanswered`: reviews with no developer reply, newest first (optional `app`, `store`, `min_rating`, `max_rating`, `days`, `limit`).
- `statify:reviews_inbox`: every app's reviews in one place, with a per-store summary and the newest reviews, unanswered low ratings first (optional `app`, `store`, `days`, `only_unanswered`, `max_rating`, `limit`).
- `statify:apple_reviews_recent`, `statify:play_reviews_recent`, `statify:ms_reviews_recent`: the newest reviews for one `app` on one store (optional `limit`).

## Workflow

1. Pick the scope from the user's words: app, store, rating range and period. If none is given, start with `statify:reviews_inbox` across all apps.
2. For "what are people saying", call `statify:reviews_digest`. Report the rating split, the average, the unanswered count and the recurring themes it returned, and quote only reviews it returned.
3. For "what still needs a reply", call `statify:reviews_unanswered` with the rating bounds the user wants. List the app, store, rating, date and the start of each review.
4. `statify:reviews_digest` and `statify:reviews_unanswered` return a real `total` and say with `truncated` when the list was cut. If it was cut, tell the user the list is partial.
5. If the user wants to reply, say that replying is a separate step: it needs extra access (the consent screen names it `reviews:write`), added through `statify:request_scopes`, and the user's explicit yes for each reply. Do not draft-and-send, and do not call any reply tool from this skill.

## Rules

- This skill only reads. Never post, edit or delete a review reply.
- Summaries must come from returned reviews. Do not invent themes or counts, and do not state a store's review figures without naming the store and the window.
- Reviews can contain personal details. Quote only what the task needs.
