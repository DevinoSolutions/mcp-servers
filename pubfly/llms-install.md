# Installing the Pubfly MCP server

Pubfly runs as a hosted remote MCP server. Do not clone, build or run anything locally.

1. Add this entry to the MCP settings file (in Cline: `cline_mcp_settings.json`). Keep `"type": "streamableHttp"` exactly as written; other spellings fall back to SSE and fail.

```json
{
  "mcpServers": {
    "pubfly": {
      "type": "streamableHttp",
      "url": "https://app.pubfly.io/api/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

2. No API key or environment variable is needed. The server uses OAuth 2.1. When the server shows as needing authentication, click **Authenticate**; a browser window opens on the Pubfly sign-in and consent screen. The user signs in (or creates an account at https://app.pubfly.io), picks a workspace and approves the access.

3. Check the connection by listing tools, then call `release_status`: it returns one row per app and store (what is live, in review, waiting). A workspace with no store connected yet returns no rows; the user connects App Store Connect, Google Play or the Microsoft Store in the app.

If the tools do not appear, remove and re-add the server, then authenticate again. Docs: https://pubfly.io/docs/mcp. Support: hello@devino.ca.
