# Demofy for Antigravity

Turn a URL and one line of intent into a narrated product demo video, and manage your Demofy demos, projects and voices.

This plugin connects [Google Antigravity](https://antigravity.google) to the hosted Demofy MCP server at `https://app.demofy.io/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time the agent calls the server, a browser window opens on the Demofy sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://demofy.io.

Skills included: `editing-demos`, `making-demo-videos`, `managing-demos`.

## Install

From the Antigravity Marketplace, once listed:

```bash
agy plugin install demofy@antigravity-plugins-official
```

Directly from this repository:

```bash
agy plugin install https://github.com/DevinoSolutions/mcp-servers/antigravity-plugins/demofy
```

Or clone the repository and run `agy plugin install ./antigravity-plugins/demofy`. In the Antigravity IDE, copy this folder into `.agents/plugins/demofy` (workspace) or `~/.gemini/config/plugins/demofy` (global).

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the Demofy operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions, with the same scopes, confirmations and audit log as a direct call.

## Support

Maintained by [Devino Solutions](https://devino.ca). Contact support@devino.ca. MIT licensed. Privacy policy: https://demofy.io/privacy.
