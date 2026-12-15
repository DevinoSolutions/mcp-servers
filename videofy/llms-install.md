# Installing the Videofy MCP server

Videofy runs as a hosted remote MCP server. Do not clone, build or run anything locally.

1. Add this entry to the MCP settings file (in Cline: `cline_mcp_settings.json`). Keep `"type": "streamableHttp"` exactly as written; other spellings fall back to SSE and fail with HTTP 405.

```json
{
  "mcpServers": {
    "videofy": {
      "type": "streamableHttp",
      "url": "https://app.videofy.now/api/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

2. No API key or environment variable is needed. The server uses OAuth 2.1. When the server shows as needing authentication, click **Authenticate**; a browser window opens on the Videofy sign-in and consent screen. The user signs in (or creates a free account at https://videofy.now) and approves the scopes.

3. Check the connection by listing tools. The server lists one tool per Videofy operation that the approved scopes reach. A tool that sends, publishes, spends or deletes something answers `CONFIRMATION_REQUIRED` first; call it again with the returned token only after the user agrees.

If the tools do not appear, remove and re-add the server, then authenticate again. Docs: https://videofy.now/llms.txt. Support: support@videofy.now.
