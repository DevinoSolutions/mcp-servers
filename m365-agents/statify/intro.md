# Statify

App store analytics: read App Store, Google Play and Microsoft Store analytics, reviews and keyword ranks, every number quality-labelled, with Statify.

## What you can ask Copilot

- How are my apps performing across the stores this month?
- Which reviews are still unanswered?
- How have my keyword ranks changed?

## Connect

- Server: `https://app.statify.now/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Statify sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Statify (https://statify.now). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://statify.now/support
- Privacy policy: https://statify.now/privacy
- Terms of use: https://statify.now/terms
- Publisher: Devino Solutions (https://devino.ca)
