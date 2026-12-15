# Pubfly for Antigravity

Google Play Console, App Store Connect and Microsoft Store releases from your AI agent: release status, listings and screenshots, TestFlight, and a watcher on App Review.

This plugin connects [Google Antigravity](https://antigravity.google) to the hosted Pubfly MCP server at `https://app.pubfly.io/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time the agent calls the server, a browser window opens on the Pubfly sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://pubfly.io.

## Install

From the Antigravity Marketplace, once listed:

```bash
agy plugin install pubfly@antigravity-plugins-official
```

Directly from this repository:

```bash
agy plugin install https://github.com/DevinoSolutions/mcp-servers/antigravity-plugins/pubfly
```

Or clone the repository and run `agy plugin install ./antigravity-plugins/pubfly`. In the Antigravity IDE, copy this folder into `.agents/plugins/pubfly` (workspace) or `~/.gemini/config/plugins/pubfly` (global).

## How the tools appear

`tools/list` shows every Pubfly operation the access you approved reaches (start with `release_status`), plus `search_tools` and `execute_typescript` to run several operations in one round trip. A store change is always a preview first: it returns the diff and a confirm token, and nothing reaches a store until you apply it.

## Support

Maintained by [Devino Solutions](https://devino.ca). Contact support@devino.ca. MIT licensed.
