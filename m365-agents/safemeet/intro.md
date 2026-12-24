# SafeMeet

Anonymous text chat: find a one-to-one chat with strangers, read and reply, leave, report or block, and manage your account in SafeMeet.

## What you can ask Copilot

- Find me a chat.
- Show the new messages in my chat and reply.
- Leave this chat and block the other person.

## Connect

- Server: `https://app.safemeet.now/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the SafeMeet sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with SafeMeet (https://safemeet.now). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.safemeet.now/support or hello@safemeet.now
- Privacy policy: https://safemeet.now/privacy
- Terms of use: https://safemeet.now/terms
- Publisher: Devino Solutions (https://devino.ca)
