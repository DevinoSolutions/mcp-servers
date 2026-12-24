# SuperBooks

Bookkeeping and invoicing: work with your SuperBooks transactions and categories, invoices, customers, receipts, time tracking and financial reports.

## What you can ask Copilot

- How much did I spend on software last month?
- Who owes me money?
- Draft an invoice for a customer.
- What is my runway?

## Connect

- Server: `https://app.superbooks.io/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the SuperBooks sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with SuperBooks (https://superbooks.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.superbooks.io/en/support or support@superbooks.io
- Privacy policy: https://superbooks.io/privacy/
- Terms of use: https://superbooks.io/terms/
- Publisher: Devino Solutions (https://devino.ca)
