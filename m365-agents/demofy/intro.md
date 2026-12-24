# Demofy

Product demo videos: turn a URL and one line of intent into a narrated demo video, and manage your Demofy demos, projects and voices.

## What you can ask Copilot

- Turn this product URL into a narrated demo video.
- List my Demofy demos and projects.
- Show the voices I can use for narration.

## Connect

- Server: `https://app.demofy.io/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Demofy sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Demofy (https://demofy.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://demofy.io/support
- Privacy policy: https://demofy.io/privacy
- Terms of use: https://demofy.io/terms
- Publisher: Devino Solutions (https://devino.ca)
