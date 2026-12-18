# Marka plugin for GitHub Copilot CLI

Search Marka listings, draft and publish them, run orders and shipping, manage billing and connected marketplaces, and contact support: everything the Marka app does, through one MCP server.

The plugin adds the hosted Marka MCP server (`https://joinmarka.com/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Marka account (https://joinmarka.com/en). Marka is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install marka@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/marka`.

2. Start Copilot CLI and ask for something that uses Marka. The first call opens a browser window on the Marka sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth marka`.
3. Run `/mcp show marka` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Marka operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call runs the operation with the same authentication and checks as calling it directly.

## Skills

- `creating-marka-listings`: Drafts a Marka listing for the user's approval, edits the draft, and publishes it only after an explicit yes.
- `finding-marka-listings`: Searches Marka for items to buy: keyword and price-range search, full details of one listing, the seller's public profile, the category list, saved searches and favourites.
- `managing-marka-orders`: Reviews the user's Marka orders as seller or buyer: lists orders by status, reads one order and its chat, and, only when the user says so, accepts or cancels an order or answers the buyer.

## Limitations

- It needs network access to joinmarka.com and a signed-in Marka account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Marka and run `/mcp auth marka` to sign in again.
- Calls act on your real Marka data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://joinmarka.com/en/privacy
- Terms: https://joinmarka.com/en/terms
- Support: https://joinmarka.com/en/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
