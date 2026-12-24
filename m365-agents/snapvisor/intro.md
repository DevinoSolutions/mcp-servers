# SnapVisor

Visual regression testing: review builds, approve or reject screenshot changes, and manage SnapVisor projects.

## What you can ask Copilot

- Which builds are waiting for my review?
- Show the screenshot changes in this build.
- Approve or reject these changes.

## Connect

- Server: `https://mcp.snapvisor.io/` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the SnapVisor sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with SnapVisor (https://snapvisor.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://snapvisor.io/support or support@snapvisor.io
- Privacy policy: https://snapvisor.io/privacy
- Terms of use: https://snapvisor.io/terms
- Publisher: Devino Solutions (https://devino.ca)
