# SafeMeet plugin for GitHub Copilot CLI

Anonymous text chat: find a one-to-one chat with strangers, read and reply, leave, report or block, and manage your account in SafeMeet.

The plugin adds the hosted SafeMeet MCP server (`https://app.safemeet.now/api/mcp`, Streamable HTTP) to Copilot CLI, plus 2 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A SafeMeet account (https://safemeet.now). SafeMeet is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install safemeet@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/safemeet`.

2. Start Copilot CLI and ask for something that uses SafeMeet. The first call opens a browser window on the SafeMeet sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth safemeet`.
3. Run `/mcp show safemeet` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the SafeMeet operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same permission, sanction, rate-limit and moderation rules the SafeMeet web app enforces.

## Skills

- `chatting-on-safemeet`: Finds a one-to-one chat on SafeMeet, reads the conversation and sends only the messages the user asks for, then leaves the chat when asked.
- `staying-safe-on-safemeet`: Gets the user out of a SafeMeet chat and handles safety actions: leaving at once, reporting the other person, blocking them, and checking or appealing a restriction on the user's own account.

## Limitations

- It needs network access to app.safemeet.now and a signed-in SafeMeet account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in SafeMeet and run `/mcp auth safemeet` to sign in again.
- Calls act on your real SafeMeet data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://safemeet.now/privacy
- Terms: https://safemeet.now/terms
- Support: hello@safemeet.now

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
