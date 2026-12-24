# Shorty plugin for GitHub Copilot CLI

Video summaries and transcripts: summarize and transcribe videos, audio files, documents and web pages with Shorty.

The plugin adds the hosted Shorty MCP server (`https://aishorty.com/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Shorty account (https://aishorty.com). Shorty is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install shorty@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/shorty`.

2. Start Copilot CLI and ask for something that uses Shorty. The first call opens a browser window on the Shorty sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth shorty`.
3. Run `/mcp show shorty` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the Shorty operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `researching-summary-library`: Searches and reads the user's saved Shorty summaries and transcriptions, answers questions from them with each source named, and reports remaining Shorty quota.
- `summarizing-sources`: Summarizes a YouTube video, web page, article, pasted text, or a file already in Shorty by starting a Shorty summary job after the user confirms, then reads back the finished summary.
- `transcribing-media`: Transcribes an audio or video URL, or adds subtitle and caption tracks to a video, by starting a Shorty job after the user confirms, then reads back the transcript.

## Limitations

- It needs network access to aishorty.com and a signed-in Shorty account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Shorty and run `/mcp auth shorty` to sign in again.
- Calls act on your real Shorty data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://aishorty.com/privacy
- Terms: https://aishorty.com/terms
- Support: https://aishorty.com/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
