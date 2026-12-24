# VoiceLabs plugin for GitHub Copilot CLI

Text to speech: generate speech from text in your voices, clone voices and transcribe audio with VoiceLabs.

The plugin adds the hosted VoiceLabs MCP server (`https://app.voicelabs.now/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A VoiceLabs account (https://voicelabs.now). VoiceLabs is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install voicelabs@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/voicelabs`.

2. Start Copilot CLI and ask for something that uses VoiceLabs. The first call opens a browser window on the VoiceLabs sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth voicelabs`.
3. Run `/mcp show voicelabs` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the VoiceLabs operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `managing-voice-library`: Lists and manages the voice profiles on a VoiceLabs account: shows voices, adds built-in preset voices, suggests a voice for a language, and clones a voice from a recording only after the user confirms the speaker consented.
- `reading-text-aloud`: Turns text into spoken audio in the user's VoiceLabs voices and hands back the audio link.
- `transcribing-audio`: Transcribes an audio file to text with VoiceLabs and finds earlier transcripts and recordings.

## Limitations

- It needs network access to app.voicelabs.now and a signed-in VoiceLabs account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in VoiceLabs and run `/mcp auth voicelabs` to sign in again.
- Calls act on your real VoiceLabs data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://voicelabs.now/privacy
- Terms: https://voicelabs.now/terms
- Support: https://voicelabs.now/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
