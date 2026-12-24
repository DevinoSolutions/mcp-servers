# Uptimely

Uptime monitoring: manage monitors, incidents, alerts and status pages, and read check results, in Uptimely.

## What you can ask Copilot

- Which of my monitors are down right now?
- Create an uptime monitor for my website.
- Open an incident and update my status page.
- Show the latest check results for this monitor.

## Connect

- Server: `https://app.getuptimely.com/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Uptimely sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Uptimely (https://getuptimely.com). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.getuptimely.com/support or hello@getuptimely.com
- Privacy policy: https://getuptimely.com/privacy
- Terms of use: https://getuptimely.com/terms
- Publisher: Devino Solutions (https://devino.ca)
