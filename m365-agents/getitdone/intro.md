# GetItDone

Task management: create, update and track tasks and projects across your GetItDone team workspaces.

## What you can ask Copilot

- Create a task called 'Prepare the quarterly review' in my project.
- What tasks are still open in my workspace?
- Mark this task as done and add a note.

## Connect

- Server: `https://app.nowgetitdone.com/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the GetItDone sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with GetItDone (https://nowgetitdone.com). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.nowgetitdone.com/support
- Privacy policy: https://nowgetitdone.com/privacy
- Terms of use: https://nowgetitdone.com/terms
- Publisher: Devino Solutions (https://devino.ca)
