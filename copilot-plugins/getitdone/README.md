# GetItDone plugin for GitHub Copilot CLI

Create, update and track tasks and projects across your GetItDone team workspaces.

The plugin adds the hosted GetItDone MCP server (`https://app.nowgetitdone.com/api/mcp`, Streamable HTTP) to Copilot CLI, plus 4 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A GetItDone account (https://nowgetitdone.com). GetItDone is a hosted service run by Devino Solutions, which also maintains this plugin. What the server lets the agent do depends on your GetItDone plan and on the scopes you approve.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install getitdone@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/getitdone`.

2. Start Copilot CLI and ask for something that uses GetItDone. The first call opens a browser window on the GetItDone sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth getitdone`.
3. Run `/mcp show getitdone` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the GetItDone operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions, with the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `capturing-tasks`: Creates, updates, links, completes, and archives GetItDone tasks, showing extracted tasks before creating them and asking before archiving.
- `investigating-tasks`: Explains a single GetItDone task in full: its content, status, dependencies, attachments, and what an attached video or screen recording shows.
- `reviewing-workload`: Summarizes what is on the user's plate in GetItDone: tasks due, in progress, in review, and blocked, per workspace or project.
- `searching-getitdone-api-docs`: Answers questions about the GetItDone developer API from its own documentation.

## Limitations

- It needs network access to app.nowgetitdone.com and a signed-in GetItDone account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in GetItDone and run `/mcp auth getitdone` to sign in again.
- Calls act on your real GetItDone data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Docs: https://nowgetitdone.com/docs/connecting-ai-assistants
- Privacy policy: https://nowgetitdone.com/privacy
- Terms: https://nowgetitdone.com/terms
- Support: https://app.nowgetitdone.com/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
