# Sendly

Transactional email and campaigns: send email, run campaigns, and manage contacts, lists and segments in Sendly.

## What you can ask Copilot

- Send a transactional email to this contact.
- Run an email campaign to my newsletter list.
- Add these people to a list and segment.

## Connect

- Server: `https://app.sendly.now/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Sendly sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Sendly (https://sendly.now). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.sendly.now/support or support@sendly.now
- Privacy policy: https://sendly.now/privacy
- Terms of use: https://sendly.now/terms
- Publisher: Devino Solutions (https://devino.ca)
