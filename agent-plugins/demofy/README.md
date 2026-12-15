# Demofy power

Turn a URL and one line of intent into a narrated product demo video, and manage your Demofy demos, projects and voices.

This power connects Kiro to the hosted Demofy MCP server at `https://app.demofy.io/api/mcp` (Streamable HTTP). There is nothing to run locally and no API key: the first time Kiro calls the server, a browser window opens on the Demofy sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. You need an account at https://demofy.io.

Skills included: `editing-demos`, `making-demo-videos`, `managing-demos`.

## Install

In Kiro, open the Powers panel, choose **Add Custom Power → Import power from GitHub** and enter `https://github.com/DevinoSolutions/mcp-servers/tree/main/agent-plugins/demofy`.

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the Demofy operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions, with the same scopes, confirmations and audit log as a direct call.

## Privacy and support

- Privacy policy: https://demofy.io/privacy
- Terms: https://demofy.io/terms
- Support: https://demofy.io/support
- Docs: https://demofy.io/docs/mcp

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
