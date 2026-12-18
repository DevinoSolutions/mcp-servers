# Caly plugin for GitHub Copilot CLI

Find open meeting times, book, reschedule and cancel meetings, and read your event types, bookings and schedules in Caly.

The plugin adds the hosted Caly MCP server (`https://mcp.trycaly.com/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A Caly account (https://trycaly.com). Caly is a hosted service run by Devino Solutions, which also maintains this plugin. What the server lets the agent do depends on your Caly plan and on the scopes you approve.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install caly@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/caly`.

2. Start Copilot CLI and ask for something that uses Caly. The first call opens a browser window on the Caly sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth caly`.
3. Run `/mcp show caly` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the Caly operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions, with the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `booking-meetings`: Books a meeting in Caly on one of the user's event types: finds a free slot, collects the attendee's details and the event type's required booking questions, confirms with the user, then creates the booking so Caly sends the invites.
- `finding-meeting-times`: Finds open times to meet in Caly: lists the user's event types, reads their working-hours schedules, and returns the free slots for an event type over a date range, in the right time zone.
- `managing-bookings`: Reviews and changes the user's Caly bookings: lists upcoming, past, cancelled or unconfirmed meetings, looks one up by attendee or time, reschedules it to a free slot, or cancels it through Caly's two-step confirmation.

## Limitations

- It needs network access to mcp.trycaly.com and a signed-in Caly account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in Caly and run `/mcp auth caly` to sign in again.
- Calls act on your real Caly data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Docs: https://trycaly.com/docs/
- Privacy policy: https://trycaly.com/privacy
- Terms: https://trycaly.com/terms
- Support: [hello@devino.ca](mailto:hello@devino.ca)

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
