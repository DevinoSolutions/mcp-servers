# Demofy plugin for GitHub Copilot CLI

Product demo videos: turn a URL and one line of intent into a narrated demo video, and manage your Demofy demos, projects and voices.

The plugin adds the hosted Demofy MCP server (`https://app.demofy.io/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Demofy account (https://demofy.io). Demofy is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install demofy@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/demofy`.

2. Start Copilot CLI and ask for something that uses Demofy. The first call opens a browser window on the Demofy sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth demofy`.
3. Run `/mcp show demofy` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Demofy operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `editing-demos`: Edits finished Demofy demos and their look: reads a demo's script beat by beat, proposes changes to narration, cuts, camera, look and voiceover without spending anything, renders the approved edit as a new demo, records a demo again when the page changed, and reads or updates the workspace brand kit (default look, brand colour, voice, closing call to action).
- `making-demo-videos`: Makes a narrated product demo video in Demofy from a web address and a sentence of intent: sharpens the brief, picks optional voice, intro, outro, music and saved login, confirms with the user, starts the demo, follows it until the video is ready, and handles a pause for a site sign-in.
- `managing-demos`: Reviews and organizes the user's Demofy demos: lists recent demos, checks one demo's status and gets its video and share link, renames it, files it into a project, creates projects, turns public share links on or off, and stops or deletes a demo through Demofy's two-step confirmation.

## Limitations

- It needs network access to app.demofy.io and a signed-in Demofy account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Demofy and run `/mcp auth demofy` to sign in again.
- Calls act on your real Demofy data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://demofy.io/privacy
- Terms: https://demofy.io/terms
- Support: https://demofy.io/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
