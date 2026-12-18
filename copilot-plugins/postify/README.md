# Postify plugin for GitHub Copilot CLI

Draft, schedule and publish social media posts to your connected channels, and read post analytics, from your Postify calendar.

The plugin adds the hosted Postify MCP server (`https://app.usepostify.com/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Postify account (https://usepostify.com). Postify is a hosted service run by Devino Solutions, which also maintains this plugin. What the server lets the agent do depends on your Postify plan and on the scopes you approve.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install postify@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/postify`.

2. Start Copilot CLI and ask for something that uses Postify. The first call opens a browser window on the Postify sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth postify`.
3. Run `/mcp show postify` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the Postify operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions, with the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `drafting-social-posts`: Writes a platform-ready social media post and saves it as a Postify draft for a connected LinkedIn, X (Twitter), Instagram, Facebook, TikTok, or other channel, then suggests posting times.
- `managing-content-calendar`: Reviews and reorganizes the social media content calendar in Postify: lists scheduled, draft, published, and failed posts, finds gaps in the posting schedule, and reschedules a post after confirmation.
- `reviewing-social-performance`: Reports how social posts performed in Postify: posts delivered, delivery rate, failures, per-channel stats, and the best times to post on each platform.

## Limitations

- It needs network access to app.usepostify.com and a signed-in Postify account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Postify and run `/mcp auth postify` to sign in again.
- Calls act on your real Postify data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Docs: https://usepostify.com/developers
- Privacy policy: https://usepostify.com/privacy
- Terms: https://usepostify.com/terms
- Support: https://app.usepostify.com/support or [hello@devino.ca](mailto:hello@devino.ca)

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
