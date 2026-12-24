# Caly

Meeting scheduling: find open meeting times, book, reschedule and cancel meetings, and read your event types, bookings and schedules in Caly.

## What you can ask Copilot

- Find open meeting times for next week.
- Book a 30-minute meeting with a new contact.
- Reschedule or cancel a booking.
- Show my event types and schedules.

## Connect

- Server: `https://mcp.trycaly.com/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Caly sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Caly (https://trycaly.com). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://trycaly.com/support/ or hello@devino.ca
- Privacy policy: https://trycaly.com/privacy/
- Terms of use: https://trycaly.com/terms/
- Publisher: Devino Solutions (https://devino.ca)
