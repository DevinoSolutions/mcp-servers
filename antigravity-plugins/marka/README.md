# Marka for Antigravity

Search Marka listings, draft and publish them, run orders and shipping, manage billing and connected marketplaces, and contact support: everything the Marka app does, through one MCP server.

This plugin connects [Google Antigravity](https://antigravity.google) to the hosted Marka MCP server at `https://joinmarka.com/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time the agent calls the server, a browser window opens on the Marka sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://joinmarka.com/en.

Skills included: `creating-marka-listings`, `finding-marka-listings`, `managing-marka-orders`.

## Install

From the Antigravity Marketplace, once listed:

```bash
agy plugin install marka@antigravity-plugins-partners
```

Directly from this repository:

```bash
agy plugin install https://github.com/DevinoSolutions/mcp-servers/antigravity-plugins/marka
```

Or clone the repository and run `agy plugin install ./antigravity-plugins/marka`. In the Antigravity IDE, copy this folder into `.agents/plugins/marka` (workspace) or `~/.gemini/config/plugins/marka` (global).

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the Marka operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call runs the operation with the same authentication and checks as calling it directly.

## Support

Maintained by [Devino Solutions](https://devino.ca). Contact support@devino.ca. MIT licensed. Privacy policy: https://joinmarka.com/en/privacy.
