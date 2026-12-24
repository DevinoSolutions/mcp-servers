# Notifly

Notification workflows: manage workflows, subscribers and topics, and trigger delivery across email, SMS, push, chat and in-app channels with Notifly.

## What you can ask Copilot

- List my notification workflows.
- Show the subscribers on this topic.
- Trigger a notification to a topic across email, SMS, push, chat and in-app channels.

## Connect

- Server: `https://api.notifly.io/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Notifly sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Notifly (https://notifly.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.notifly.io/support or support@notifly.io
- Privacy policy: https://notifly.io/privacy
- Terms of use: https://notifly.io/terms
- Publisher: Devino Solutions (https://devino.ca)
