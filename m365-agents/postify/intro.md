# Postify

Social media scheduling: draft, schedule and publish posts to your connected channels, and read post analytics, from your Postify calendar.

## What you can ask Copilot

- What is scheduled next week and where are the gaps in my calendar?
- Draft a LinkedIn post about our launch.
- Schedule this post for Tuesday at 9 am.
- How did my posts perform last month?

## Connect

- Server: `https://app.usepostify.com/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Postify sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Postify (https://usepostify.com). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.usepostify.com/support or hello@devino.ca
- Privacy policy: https://usepostify.com/privacy
- Terms of use: https://usepostify.com/terms
- Publisher: Devino Solutions (https://devino.ca)
