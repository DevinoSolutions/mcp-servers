# Videofy MCP server

Describe a marketing video in one sentence and Videofy makes it with your product's words, logo and colors, plus music.

![Videofy](assets/logo.png)

- Endpoint: `https://app.videofy.now/api/mcp` (Streamable HTTP, OAuth 2.1)
- Product: https://videofy.now
- Docs: https://videofy.now/llms.txt

## Install

The server is remote, so there is nothing to run locally. It signs you in with OAuth 2.1 (PKCE, dynamic client registration, RFC 9728 metadata): the first time your client calls it, a browser window opens on the Videofy sign-in and consent screen, where you choose what the assistant may do.

**Cursor:** install the `videofy` plugin from the Cursor Marketplace, or [add the server in one click](https://cursor.com/install-mcp?name=videofy&config=eyJ1cmwiOiJodHRwczovL2FwcC52aWRlb2Z5Lm5vdy9hcGkvbWNwIn0%3D), or put this in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "videofy": {
      "url": "https://app.videofy.now/api/mcp"
    }
  }
}
```

**Kiro:** [add the server in one click](https://kiro.dev/launch/mcp/add?name=videofy&config=%7B%22url%22%3A%22https%3A%2F%2Fapp.videofy.now%2Fapi%2Fmcp%22%2C%22disabled%22%3Afalse%2C%22autoApprove%22%3A%5B%5D%7D)

**Cline:** ask Cline to "install the Videofy MCP server from https://github.com/DevinoSolutions/mcp-servers/tree/main/videofy" (it follows [llms-install.md](llms-install.md)), or add this to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "videofy": {
      "type": "streamableHttp",
      "url": "https://app.videofy.now/api/mcp",
      "disabled": false
    }
  }
}
```

**VS Code (Copilot agent mode):** [install in one click](https://insiders.vscode.dev/redirect/mcp/install?name=videofy&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapp.videofy.now%2Fapi%2Fmcp%22%7D), or add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "videofy": {
      "type": "http",
      "url": "https://app.videofy.now/api/mcp"
    }
  }
}
```

**Claude Code:** `claude mcp add --transport http videofy https://app.videofy.now/api/mcp`

**Claude and ChatGPT:** add `https://app.videofy.now/api/mcp` as a custom connector (remote MCP server, OAuth sign-in).

**Any other MCP client:** Streamable HTTP endpoint `https://app.videofy.now/api/mcp`. It is also published in the official MCP Registry.

## How the tools appear

The server lists one MCP tool per Videofy operation, and only the tools the scopes you approved reach appear in `tools/list`. A tool that sends, publishes, spends or deletes something first answers `CONFIRMATION_REQUIRED` with what it would do and a token; it runs only when called again with that token.

## Links

- Privacy policy: https://videofy.now/privacy
- Terms: https://videofy.now/terms
- Support: [support@videofy.now](mailto:support@videofy.now)
