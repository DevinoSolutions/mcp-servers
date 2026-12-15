# Pubfly power

Google Play Console, App Store Connect and Microsoft Store releases from your AI agent: release status, listings and screenshots, TestFlight, and a watcher on App Review.

This power connects Kiro to the hosted Pubfly MCP server at `https://app.pubfly.io/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time Kiro calls the server, a browser window opens on the Pubfly sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://pubfly.io.

## Install

In Kiro, open the Powers panel, choose **Add Custom Power → Import power from GitHub** and enter `https://github.com/DevinoSolutions/mcp-servers/tree/main/agent-plugins/pubfly`.

## How the tools appear

`tools/list` shows every Pubfly operation the access you approved reaches (start with `release_status`), plus `search_tools` and `execute_typescript` to run several operations in one round trip. A store change is always a preview first: it returns the diff and a confirm token, and nothing reaches a store until you apply it.

## Privacy and support

- Privacy policy: https://pubfly.io/privacy
- Terms: https://pubfly.io/terms
- Support: https://app.pubfly.io/support or [hello@devino.ca](mailto:hello@devino.ca)
- Docs: https://pubfly.io/docs/mcp

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
