# doDomain

Custom domains: connect your customers' custom domains to your product with guided DNS setup, verification and certificates, managed from doDomain.

## What you can ask Copilot

- Start connecting my customer's custom domain to my product.
- Check whether the DNS records for this domain are verified.
- Show the certificate status for my connected domains.

## Connect

- Server: `https://app.dodomain.io/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the doDomain sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with doDomain (https://dodomain.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.dodomain.io/support or support@dodomain.io
- Privacy policy: https://dodomain.io/privacy
- Terms of use: https://dodomain.io/terms
- Publisher: Devino Solutions (https://devino.ca)
