# Pubfly

App store releases: check release status, edit store listings (previewed, sent only once you confirm), see TestFlight and watch App Review on Google Play, App Store Connect and Microsoft Store.

## What you can ask Copilot

- What is the release status of my apps in each store?
- Show my store listings and screenshots.
- Give me the TestFlight overview for my iOS app.
- Is App Review waiting on me for anything?

## Connect

- Server: `https://app.pubfly.io/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Pubfly sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Pubfly (https://pubfly.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.pubfly.io/support or hello@devino.ca
- Privacy policy: https://pubfly.io/privacy
- Terms of use: https://pubfly.io/terms
- Publisher: Devino Solutions (https://devino.ca)
