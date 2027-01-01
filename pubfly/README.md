# Pubfly MCP server

Google Play Console, App Store Connect and Microsoft Store releases from your AI agent: release status, listings and screenshots, TestFlight, and a watcher on App Review. Every store change is previewed and only sent once you confirm it.

![Pubfly](assets/logo.png)

- Endpoint: `https://app.pubfly.io/api/mcp` (Streamable HTTP, OAuth 2.1)
- Product: https://pubfly.io
- Docs: https://pubfly.io/docs/mcp

## Install

The server is remote, so there is nothing to run locally. It signs you in with OAuth 2.1 (PKCE, dynamic client registration, RFC 9728 metadata): the first time your client calls it, a browser window opens on the Pubfly sign-in and consent screen, where you pick the workspace and the access the assistant gets.

**Cline:** ask Cline to "install the Pubfly MCP server from https://github.com/DevinoSolutions/mcp-servers/tree/main/pubfly" (it follows [llms-install.md](llms-install.md)), or add this to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "pubfly": {
      "type": "streamableHttp",
      "url": "https://app.pubfly.io/api/mcp",
      "disabled": false
    }
  }
}
```

**Cursor:** put this in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "pubfly": {
      "url": "https://app.pubfly.io/api/mcp"
    }
  }
}
```

**Kiro:** [add the server in one click](https://kiro.dev/launch/mcp/add?name=pubfly&config=%7B%22url%22%3A%22https%3A%2F%2Fapp.pubfly.io%2Fapi%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

**VS Code (Copilot agent mode):** add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "pubfly": {
      "type": "http",
      "url": "https://app.pubfly.io/api/mcp"
    }
  }
}
```

**Claude Code:** `claude mcp add --transport http pubfly https://app.pubfly.io/api/mcp`

**Claude and ChatGPT:** add `https://app.pubfly.io/api/mcp` as a custom connector (remote MCP server, OAuth sign-in).

**Any other MCP client:** Streamable HTTP endpoint `https://app.pubfly.io/api/mcp`. It is also published in the official MCP Registry as `io.pubfly/pubfly`.

## How the tools appear

`tools/list` shows every Pubfly operation the access you approved reaches (start with `release_status`), plus `search_tools` and `execute_typescript` to run several operations in one round trip, and `request_scopes` to ask for more access. A store change is always a preview first: it returns the diff and a confirm token, and nothing reaches a store until you apply it. Store writes start off; a workspace owner or admin turns them on in the app.

## Links

- Privacy policy: https://pubfly.io/privacy
- Terms: https://pubfly.io/terms
- Support: https://app.pubfly.io/support or [hello@devino.ca](mailto:hello@devino.ca)
