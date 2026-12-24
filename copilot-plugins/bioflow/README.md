# BioFlow plugin for GitHub Copilot CLI

Link in bio: edit and publish your page, its links and blocks, and read page analytics and signups from BioFlow.

The plugin adds the hosted BioFlow MCP server (`https://app.getbioflow.com/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A BioFlow account (https://getbioflow.com). BioFlow is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install bioflow@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/bioflow`.

2. Start Copilot CLI and ask for something that uses BioFlow. The first call opens a browser window on the BioFlow sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth bioflow`.
3. Run `/mcp show bioflow` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the BioFlow operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `analyzing-page-performance`: Reports how a BioFlow link-in-bio page performs and who it captured: views, link clicks, CTR, top links, referrers, tip revenue, newsletter and lead signups, contacts, and uploaded files.
- `editing-page-drafts`: Edits the draft of a BioFlow link-in-bio page: adds, changes, removes, or reorders links, images, products, newsletter signups, booking embeds, and other blocks, renames a page, or creates a new page.
- `publishing-pages`: Publishes or schedules a BioFlow page's draft so it goes live, after showing a preview of what changes and getting the user's confirmation.

## Limitations

- It needs network access to app.getbioflow.com and a signed-in BioFlow account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in BioFlow and run `/mcp auth bioflow` to sign in again.
- Calls act on your real BioFlow data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://app.getbioflow.com/privacy
- Terms: https://app.getbioflow.com/terms
- Support: https://app.getbioflow.com/support or [hello@devino.ca](mailto:hello@devino.ca)

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
