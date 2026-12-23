# upAPI

Call a catalog of ready-to-use APIs through one upAPI account and key, without signing up for each upstream service.

## What you can ask Copilot

- Find an API in the upAPI catalog for this task.
- Call that API and return the result.
- Show my upAPI usage.

## Connect

- Server: `https://app.upapi.io/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the upAPI sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with upAPI (https://upapi.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.upapi.io/support or support@upapi.io
- Privacy policy: https://upapi.io/privacy
- Terms of use: https://upapi.io/terms
- Publisher: Devino Solutions (https://devino.ca)
