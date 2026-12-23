# Marka

Search Marka listings, draft and publish them, run orders and shipping, manage billing and connected marketplaces, and contact support: everything the Marka app does, through one MCP server.

## What you can ask Copilot

- Search Marka listings for a product.
- Draft a new listing and publish it.
- Show my open orders and shipping status.
- Which marketplaces are connected to my account?

## Connect

- Server: `https://joinmarka.com/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Marka sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Marka (https://joinmarka.com/en). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://joinmarka.com/en/support
- Privacy policy: https://joinmarka.com/en/privacy
- Terms of use: https://joinmarka.com/en/terms
- Publisher: Devino Solutions (https://devino.ca)
