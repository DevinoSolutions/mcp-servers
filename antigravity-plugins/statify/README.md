# Statify for Antigravity

Read App Store, Google Play and Microsoft Store analytics, reviews and keyword ranks, every number quality-labelled, with Statify.

This plugin connects [Google Antigravity](https://antigravity.google) to the hosted Statify MCP server at `https://app.statify.now/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time the agent calls the server, a browser window opens on the Statify sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://statify.now.

## Install

From the Antigravity Marketplace, once listed:

```bash
agy plugin install statify@antigravity-plugins-official
```

Directly from this repository:

```bash
agy plugin install https://github.com/DevinoSolutions/mcp-servers/antigravity-plugins/statify
```

Or clone the repository and run `agy plugin install ./antigravity-plugins/statify`. In the Antigravity IDE, copy this folder into `.agents/plugins/statify` (workspace) or `~/.gemini/config/plugins/statify` (global).

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the Statify operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions, with the same scopes, confirmations and audit log as a direct call.

## Support

Maintained by [Devino Solutions](https://devino.ca). Contact support@devino.ca. MIT licensed. Privacy policy: https://statify.now/privacy.
