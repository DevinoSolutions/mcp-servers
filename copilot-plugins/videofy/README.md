# Videofy plugin for GitHub Copilot CLI

Marketing video: describe a video in one sentence and Videofy plans it, records your real product, narrates it in your voice and edits it.

The plugin adds the hosted Videofy MCP server (`https://app.videofy.now/api/mcp`, Streamable HTTP) to Copilot CLI. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Videofy account (https://videofy.now). Videofy is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install videofy@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/videofy`.

2. Start Copilot CLI and ask for something that uses Videofy. The first call opens a browser window on the Videofy sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth videofy`.
3. Run `/mcp show videofy` to check the connection and see its tools.

## How the tools appear

The server lists one MCP tool per Videofy operation, and only the tools the scopes you approved reach appear in `tools/list`. A tool that sends, publishes, spends or deletes something first answers `CONFIRMATION_REQUIRED` with what it would do and a token; it runs only when called again with that token.

## Limitations

- It needs network access to app.videofy.now and a signed-in Videofy account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Videofy and run `/mcp auth videofy` to sign in again.
- Calls act on your real Videofy data.

## Links

- Privacy policy: https://videofy.now/privacy
- Terms: https://videofy.now/terms
- Support: [support@videofy.now](mailto:support@videofy.now)

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
