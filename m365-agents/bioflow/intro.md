# BioFlow

Link in bio: edit and publish your page, its links and blocks, and read page analytics and signups from BioFlow.

## What you can ask Copilot

- Add a new link to my bio page and move it to the top.
- Schedule my page to publish on Friday morning.
- How many people clicked my links last week?
- Show my latest signups.

## Connect

- Server: `https://app.getbioflow.com/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the BioFlow sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with BioFlow (https://getbioflow.com). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.getbioflow.com/support or hello@devino.ca
- Privacy policy: https://app.getbioflow.com/privacy
- Terms of use: https://app.getbioflow.com/terms
- Publisher: Devino Solutions (https://devino.ca)
