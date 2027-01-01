# Demofy MCP server

Turn a URL and one line of intent into a narrated product demo video, and manage your Demofy demos, projects and voices.

![Demofy](assets/logo.png)

- Endpoint: `https://app.demofy.io/api/mcp` (Streamable HTTP, OAuth 2.1)
- Product: https://demofy.io
- Docs: https://demofy.io/docs/mcp

## Install

The server is remote, so there is nothing to run locally. It signs you in with OAuth 2.1 (PKCE, dynamic client registration, RFC 9728 metadata): the first time your client calls it, a browser window opens on the Demofy sign-in and consent screen, where you choose what the assistant may do.

**Cursor:** install the `demofy` plugin from the Cursor Marketplace, or [add the server in one click](https://cursor.com/install-mcp?name=demofy&config=eyJ1cmwiOiJodHRwczovL2FwcC5kZW1vZnkuaW8vYXBpL21jcCJ9), or put this in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "demofy": {
      "url": "https://app.demofy.io/api/mcp"
    }
  }
}
```

**Kiro:** [add the server in one click](https://kiro.dev/launch/mcp/add?name=demofy&config=%7B%22url%22%3A%22https%3A%2F%2Fapp.demofy.io%2Fapi%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

**Cline:** ask Cline to "install the Demofy MCP server from https://github.com/DevinoSolutions/mcp-servers/tree/main/demofy" (it follows [llms-install.md](llms-install.md)), or add this to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "demofy": {
      "type": "streamableHttp",
      "url": "https://app.demofy.io/api/mcp",
      "disabled": false
    }
  }
}
```

**VS Code (Copilot agent mode):** [install in one click](https://insiders.vscode.dev/redirect/mcp/install?name=demofy&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapp.demofy.io%2Fapi%2Fmcp%22%7D), or add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "demofy": {
      "type": "http",
      "url": "https://app.demofy.io/api/mcp"
    }
  }
}
```

**Claude Code:** `claude mcp add --transport http demofy https://app.demofy.io/api/mcp`

**Claude and ChatGPT:** add `https://app.demofy.io/api/mcp` as a custom connector (remote MCP server, OAuth sign-in).

**Any other MCP client:** Streamable HTTP endpoint `https://app.demofy.io/api/mcp`. It is also published in the official MCP Registry.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Demofy operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills (Cursor plugin)

- `editing-demos`
- `making-demo-videos`
- `managing-demos`

## Links

- Privacy policy: https://demofy.io/privacy
- Terms: https://demofy.io/terms
- Support: https://demofy.io/support
