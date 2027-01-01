# Statify MCP server

Read App Store, Google Play and Microsoft Store analytics, reviews and keyword ranks, every number quality-labelled, with Statify.

![Statify](assets/logo.png)

- Endpoint: `https://app.statify.now/api/mcp` (Streamable HTTP, OAuth 2.1)
- Product: https://statify.now
- Docs: https://statify.now/docs/mcp

## Install

The server is remote, so there is nothing to run locally. It signs you in with OAuth 2.1 (PKCE, dynamic client registration, RFC 9728 metadata): the first time your client calls it, a browser window opens on the Statify sign-in and consent screen, where you choose what the assistant may do.

**Cursor:** install the `statify` plugin from the Cursor Marketplace, or [add the server in one click](https://cursor.com/install-mcp?name=statify&config=eyJ1cmwiOiJodHRwczovL2FwcC5zdGF0aWZ5Lm5vdy9hcGkvbWNwIn0%3D), or put this in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "statify": {
      "url": "https://app.statify.now/api/mcp"
    }
  }
}
```

**Kiro:** [add the server in one click](https://kiro.dev/launch/mcp/add?name=statify&config=%7B%22url%22%3A%22https%3A%2F%2Fapp.statify.now%2Fapi%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

**Cline:** ask Cline to "install the Statify MCP server from https://github.com/DevinoSolutions/mcp-servers/tree/main/statify" (it follows [llms-install.md](llms-install.md)), or add this to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "statify": {
      "type": "streamableHttp",
      "url": "https://app.statify.now/api/mcp",
      "disabled": false
    }
  }
}
```

**VS Code (Copilot agent mode):** [install in one click](https://insiders.vscode.dev/redirect/mcp/install?name=statify&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapp.statify.now%2Fapi%2Fmcp%22%7D), or add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "statify": {
      "type": "http",
      "url": "https://app.statify.now/api/mcp"
    }
  }
}
```

**Claude Code:** `claude mcp add --transport http statify https://app.statify.now/api/mcp`

**Claude and ChatGPT:** add `https://app.statify.now/api/mcp` as a custom connector (remote MCP server, OAuth sign-in).

**Any other MCP client:** Streamable HTTP endpoint `https://app.statify.now/api/mcp`. It is also published in the official MCP Registry.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Statify operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Links

- Privacy policy: https://statify.now/privacy
- Terms: https://statify.now/terms
- Support: https://statify.now/support
