# SafeMeet MCP server

Anonymous one-to-one text chat with strangers: find a chat, read and reply, leave, report or block, and manage your account.

![SafeMeet](assets/logo.png)

- Endpoint: `https://app.safemeet.now/api/mcp` (Streamable HTTP, OAuth 2.1)
- Product: https://safemeet.now
- Docs: https://safemeet.now/docs/agents

## Install

The server is remote, so there is nothing to run locally. It signs you in with OAuth 2.1 (PKCE, dynamic client registration, RFC 9728 metadata): the first time your client calls it, a browser window opens on the SafeMeet sign-in and consent screen, where you choose what the assistant may do.

**Cursor:** [add the server in one click](https://cursor.com/install-mcp?name=safemeet&config=eyJ1cmwiOiJodHRwczovL2FwcC5zYWZlbWVldC5ub3cvYXBpL21jcCJ9), or put this in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "safemeet": {
      "url": "https://app.safemeet.now/api/mcp"
    }
  }
}
```

**Kiro:** [add the server in one click](https://kiro.dev/launch/mcp/add?name=safemeet&config=%7B%22url%22%3A%22https%3A%2F%2Fapp.safemeet.now%2Fapi%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

**Cline:** ask Cline to "install the SafeMeet MCP server from https://github.com/DevinoSolutions/mcp-servers/tree/main/safemeet" (it follows [llms-install.md](llms-install.md)), or add this to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "safemeet": {
      "type": "streamableHttp",
      "url": "https://app.safemeet.now/api/mcp",
      "disabled": false
    }
  }
}
```

**VS Code (Copilot agent mode):** [install in one click](https://insiders.vscode.dev/redirect/mcp/install?name=safemeet&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapp.safemeet.now%2Fapi%2Fmcp%22%7D), or add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "safemeet": {
      "type": "http",
      "url": "https://app.safemeet.now/api/mcp"
    }
  }
}
```

**Claude Code:** `claude mcp add --transport http safemeet https://app.safemeet.now/api/mcp`

**Claude and ChatGPT:** add `https://app.safemeet.now/api/mcp` as a custom connector (remote MCP server, OAuth sign-in).

**Any other MCP client:** Streamable HTTP endpoint `https://app.safemeet.now/api/mcp`.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the SafeMeet operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same permission, sanction, rate-limit and moderation rules the SafeMeet web app enforces.

## Links

- Privacy policy: https://safemeet.now/privacy
- Terms: https://safemeet.now/terms
- Support: hello@safemeet.now
