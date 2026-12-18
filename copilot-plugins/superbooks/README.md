# SuperBooks plugin for GitHub Copilot CLI

Work with your SuperBooks books: transactions and categories, invoices, customers, receipts, time tracking and financial reports.

The plugin adds the hosted SuperBooks MCP server (`https://app.superbooks.io/mcp`, Streamable HTTP) to Copilot CLI, plus 4 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A SuperBooks account (https://superbooks.io). SuperBooks is a hosted service run by Devino Solutions, which also maintains this plugin. What the server lets the agent do depends on your SuperBooks plan and on the scopes you approve.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install superbooks@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/superbooks`.

2. Start Copilot CLI and ask for something that uses SuperBooks. The first call opens a browser window on the SuperBooks sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth superbooks`.
3. Run `/mcp show superbooks` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: it exposes `search_tools` and `execute_typescript`. The agent calls `search_tools` to see the SuperBooks operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions, with the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `chasing-unpaid-invoices`: Reviews money owed to the business in SuperBooks: unpaid and overdue invoices, who owes the most, the total outstanding, and an open invoice's details, and drafts a reminder for the user to send.
- `cleaning-up-bookkeeping`: Tidies up SuperBooks transactions and receipts: categorizes or recategorizes transactions, fixes a transaction's category or status, finds uncategorized spending, matches receipts and bills in the inbox to transactions, and finds documents.
- `drafting-invoices`: Drafts a SuperBooks invoice for a customer, optionally from tracked time, creates the customer if needed, and sends it only after an explicit confirmation naming the invoice and recipient.
- `reading-financial-reports`: Reports how the business is doing from SuperBooks data: profit and loss, revenue, spending by category, burn rate, runway, account balances, top customers, and recurring expenses.

## Limitations

- It needs network access to app.superbooks.io and a signed-in SuperBooks account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in SuperBooks and run `/mcp auth superbooks` to sign in again.
- Calls act on your real SuperBooks data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Docs: https://docs.superbooks.io/mcp
- Privacy policy: https://superbooks.io/privacy/
- Terms: https://superbooks.io/terms/
- Support: [support@superbooks.io](mailto:support@superbooks.io)

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
