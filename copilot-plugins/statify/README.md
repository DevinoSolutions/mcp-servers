# Statify plugin for GitHub Copilot CLI

App store analytics: read App Store, Google Play and Microsoft Store analytics, reviews and keyword ranks, every number quality-labelled, with Statify.

The plugin adds the hosted Statify MCP server (`https://app.statify.now/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Statify account (https://statify.now). Statify is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install statify@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/statify`.

2. Start Copilot CLI and ask for something that uses Statify. The first call opens a browser window on the Statify sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth statify`.
3. Run `/mcp show statify` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Statify operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `checking-keyword-ranks`: Reads keyword rankings and store search data in Statify: the keyword sets tracked per app, rank history over time, and a public store search or app listing lookup for competitor and ASO research.
- `reading-app-analytics`: Reads the user's App Store, Google Play and Microsoft Store analytics in Statify: how fresh the data is, a per-app overview of downloads, conversion and ratings, funnels, period-over-period changes, biggest movers, revenue, subscriptions and app health.
- `reviewing-app-feedback`: Reads the user's store reviews in Statify: a digest of ratings and recurring complaints, reviews still waiting for a developer reply, a per-app inbox, and the newest reviews on the App Store, Google Play and Microsoft Store.

## Limitations

- It needs network access to app.statify.now and a signed-in Statify account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Statify and run `/mcp auth statify` to sign in again.
- Calls act on your real Statify data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://statify.now/privacy
- Terms: https://statify.now/terms
- Support: https://statify.now/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
