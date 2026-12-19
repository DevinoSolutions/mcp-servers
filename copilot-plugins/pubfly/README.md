# Pubfly plugin for GitHub Copilot CLI

Google Play Console, App Store Connect and Microsoft Store releases from your AI agent: release status, listings and screenshots, TestFlight, and a watcher on App Review. Every store change is previewed and only sent once you confirm it.

The plugin adds the hosted Pubfly MCP server (`https://app.pubfly.io/api/mcp`, Streamable HTTP) to Copilot CLI. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Pubfly account (https://pubfly.io). Pubfly is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install pubfly@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/pubfly`.

2. Start Copilot CLI and ask for something that uses Pubfly. The first call opens a browser window on the Pubfly sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth pubfly`.
3. Run `/mcp show pubfly` to check the connection and see its tools.

## How the tools appear

`tools/list` shows every Pubfly operation the access you approved reaches (start with `release_status`), plus `search_tools` and `execute_typescript` to run several operations in one round trip, and `request_scopes` to ask for more access. A store change is always a preview first: it returns the diff and a confirm token, and nothing reaches a store until you apply it. Store writes start off; a workspace owner or admin turns them on in the app.

## Limitations

- It needs network access to app.pubfly.io and a signed-in Pubfly account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Pubfly and run `/mcp auth pubfly` to sign in again.
- Calls act on your real Pubfly data.

## Links

- Privacy policy: https://pubfly.io/privacy
- Terms: https://pubfly.io/terms
- Support: https://app.pubfly.io/support or [hello@devino.ca](mailto:hello@devino.ca)

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
