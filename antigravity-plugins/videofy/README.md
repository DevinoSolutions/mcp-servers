# Videofy for Antigravity

Describe a marketing video in one sentence and Videofy plans it, records your real product, narrates it in your voice and edits it.

This plugin connects [Google Antigravity](https://antigravity.google) to the hosted Videofy MCP server at `https://app.videofy.now/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time the agent calls the server, a browser window opens on the Videofy sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://videofy.now.

## Install

From the Antigravity Marketplace, once listed:

```bash
agy plugin install videofy@antigravity-plugins-official
```

Directly from this repository:

```bash
agy plugin install https://github.com/DevinoSolutions/mcp-servers/antigravity-plugins/videofy
```

Or clone the repository and run `agy plugin install ./antigravity-plugins/videofy`. In the Antigravity IDE, copy this folder into `.agents/plugins/videofy` (workspace) or `~/.gemini/config/plugins/videofy` (global).

## How the tools appear

The server lists one MCP tool per Videofy operation, and only the tools the scopes you approved reach appear. A tool that sends, publishes, spends or deletes something first answers `CONFIRMATION_REQUIRED` with what it would do and a token; it runs only when called again with that token.

## Support

Maintained by [Devino Solutions](https://devino.ca). Contact support@devino.ca. MIT licensed.
