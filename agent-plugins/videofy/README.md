# Videofy power

Describe a marketing video in one sentence and Videofy plans it, records your real product, narrates it in your voice and edits it.

This power connects Kiro to the hosted Videofy MCP server at `https://app.videofy.now/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time Kiro calls the server, a browser window opens on the Videofy sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://videofy.now.

## Install

In Kiro, open the Powers panel, choose **Add Custom Power → Import power from GitHub** and enter `https://github.com/DevinoSolutions/mcp-servers/tree/main/agent-plugins/videofy`.

## How the tools appear

The server lists one MCP tool per Videofy operation, and only the tools the scopes you approved reach appear. A tool that sends, publishes, spends or deletes something first answers `CONFIRMATION_REQUIRED` with what it would do and a token; it runs only when called again with that token.

## Privacy and support

- Privacy policy: https://videofy.now/privacy
- Terms: https://videofy.now/terms
- Support: [support@videofy.now](mailto:support@videofy.now)
- Docs: https://videofy.now/llms.txt

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
