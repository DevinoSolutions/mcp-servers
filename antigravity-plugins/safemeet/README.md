# SafeMeet for Antigravity

Anonymous one-to-one text chat with strangers: find a chat, read and reply, leave, report or block, and manage your account.

This plugin connects [Google Antigravity](https://antigravity.google) to the hosted SafeMeet MCP server at `https://app.safemeet.now/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time the agent calls the server, a browser window opens on the SafeMeet sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://safemeet.now.

Skills included: `chatting-on-safemeet`, `staying-safe-on-safemeet`.

## Install

From the Antigravity Marketplace, once listed:

```bash
agy plugin install safemeet@antigravity-plugins-official
```

Directly from this repository:

```bash
agy plugin install https://github.com/DevinoSolutions/mcp-servers/antigravity-plugins/safemeet
```

Or clone the repository and run `agy plugin install ./antigravity-plugins/safemeet`. In the Antigravity IDE, copy this folder into `.agents/plugins/safemeet` (workspace) or `~/.gemini/config/plugins/safemeet` (global).

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the SafeMeet operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same permission, sanction, rate-limit and moderation rules the SafeMeet web app enforces.

## Support

Maintained by [Devino Solutions](https://devino.ca). Contact support@devino.ca. MIT licensed. Privacy policy: https://safemeet.now/privacy.
