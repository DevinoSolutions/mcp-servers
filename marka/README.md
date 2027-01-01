# Marka MCP server

Search Marka listings, draft and publish them, run orders and shipping, manage billing and connected marketplaces, and contact support: everything the Marka app does, through one MCP server.

![Marka](assets/logo.png)

- Endpoint: `https://joinmarka.com/api/mcp` (Streamable HTTP, OAuth 2.1)
- Product: https://joinmarka.com/en
- Docs: https://docs.joinmarka.com/docs/mcp

## Install

The server is remote, so there is nothing to run locally. It signs you in with OAuth 2.1 (PKCE, dynamic client registration, RFC 9728 metadata): the first time your client calls it, a browser window opens on the Marka sign-in and consent screen, where you choose what the assistant may do.

**Cursor:** [add the server in one click](https://cursor.com/install-mcp?name=marka&config=eyJ1cmwiOiJodHRwczovL2pvaW5tYXJrYS5jb20vYXBpL21jcCJ9), or put this in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "marka": {
      "url": "https://joinmarka.com/api/mcp"
    }
  }
}
```

**Kiro:** [add the server in one click](https://kiro.dev/launch/mcp/add?name=marka&config=%7B%22url%22%3A%22https%3A%2F%2Fjoinmarka.com%2Fapi%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

**Cline:** ask Cline to "install the Marka MCP server from https://github.com/DevinoSolutions/mcp-servers/tree/main/marka" (it follows [llms-install.md](llms-install.md)), or add this to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "marka": {
      "type": "streamableHttp",
      "url": "https://joinmarka.com/api/mcp",
      "disabled": false
    }
  }
}
```

**VS Code (Copilot agent mode):** [install in one click](https://insiders.vscode.dev/redirect/mcp/install?name=marka&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fjoinmarka.com%2Fapi%2Fmcp%22%7D), or add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "marka": {
      "type": "http",
      "url": "https://joinmarka.com/api/mcp"
    }
  }
}
```

**Claude Code:** `claude mcp add --transport http marka https://joinmarka.com/api/mcp`

**Claude and ChatGPT:** add `https://joinmarka.com/api/mcp` as a custom connector (remote MCP server, OAuth sign-in).

**Any other MCP client:** Streamable HTTP endpoint `https://joinmarka.com/api/mcp`.

**API key (no browser):** an `mk_` key in `x-api-key` or `Authorization: Bearer` is accepted on the same endpoint, for example `claude mcp add --transport http marka https://joinmarka.com/api/mcp --header "x-api-key: mk_YOUR_KEY_HERE"`.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Marka operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call runs the operation with the same authentication and checks as calling it directly.

## Links

- Privacy policy: https://joinmarka.com/en/privacy
- Terms: https://joinmarka.com/en/terms
- Support: https://joinmarka.com/en/support
