# Statify plugin for GitHub Copilot CLI

Read App Store, Google Play and Microsoft Store analytics, reviews and keyword ranks, every number quality-labelled, with Statify.

The plugin adds the hosted Statify MCP server (`https://app.statify.now/api/mcp`, Streamable HTTP) to Copilot CLI. Nothing runs locally and there is no API key to configure.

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

2. Start Copilot CLI and ask for something that uses Statify. The first call opens a browser window on the Statify sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do.
3. Run `/mcp show statify` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Statify operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Limitations

- It needs network access to app.statify.now and a signed-in Statify account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Statify and sign in again.
- Calls act on your real Statify data.

## Links

- Privacy policy: https://statify.now/privacy
- Terms: https://statify.now/terms
- Support: https://statify.now/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
