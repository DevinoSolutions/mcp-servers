# Submitting the Microsoft 365 Copilot packages (owner and tester guide)

Packages: one zip per product at `m365-agents/<slug>/<slug>.zip` (16 products; Videofy, Statify, uNotes and upAPI are held back, see "Held back"). Listing text for every product is in `LISTINGS.md`. Nothing here has been uploaded, signed in or accepted by the build. Package format and sources: Microsoft Learn "Microsoft MCP server certification overview" (https://learn.microsoft.com/en-us/mcp-servers/mcp-certification) and the "step-by-step submission guide" (https://learn.microsoft.com/en-us/partner-center/marketplace-offers/add-in-submission-guide).

Do not paste credentials, tokens or reviewer passwords into this repository. They go only into the Partner Center "Notes for certification" box.

## Before you start (owner only)

1. Sign in to Partner Center at https://partner.microsoft.com/dashboard/home with the work account that owns the seller.
2. Switch to seller **96046430** (avatar menu, then Account settings, then pick the account). Check that Account settings, Programs lists "Microsoft 365 and Copilot" as enrolled and the publisher is verified. Seller 91001990 is not enrolled in that program. The publisher cannot be changed after an offer is created.
3. Accepting the Microsoft Publisher Agreement and any identity or business verification prompt is a legal step only the owner takes.

## One offer per product (repeat for each zip)

1. Marketplace offers tile, then the **Microsoft 365 and Copilot** tab, then **+ New offer**, then **Apps and Agents for M365 and Copilot** (the offer type Microsoft names for MCP certification submissions).
2. Name: the product name exactly as in `manifest.json` `name.short` (see `LISTINGS.md`). Select **Check availability**, keep publisher 96046430, **Create**. The publisher name must match `developer.name` ("Devino Solutions").
3. **Product setup:** Apple Store listing: No. Microsoft Entra ID or SSO: No (sign-in is the product's own OAuth). Additional purchases: tick only if the reviewer needs a paid plan; if ticked, the test credentials must be in the notes. Lead management: leave. **Save draft**.
4. **Packages:** drag `<slug>.zip` into the grey box. Wait until the manifest check shows Complete. If it shows an error, copy the message and fix the data file in `m365-agents/products.json`, never the generated files.
5. **Properties:** pick 1 to 3 categories (proposals in `LISTINGS.md`; the list is only visible in Partner Center). Legal and support info: End User License Agreement link = the Terms URL; Privacy policy link = the Privacy URL; Support document link = the Support URL (all in `LISTINGS.md`, all returned HTTP 200 without sign-in to a browser-like client on 2026-12-23; unotes.net returns 403 to non-browser clients, so test its links in a browser (uNotes is held back anyway)). Do not choose Standard Contract unless you want Microsoft's EULA instead of the product terms. **Save**.
6. **Marketplace listings:** language English (United States). Summary = short description, Description = long description (Markdown allowed), search keywords from `LISTINGS.md`, icons = `Color.png` from the package (must match the manifest icon), support and privacy links as above. **Screenshots are required and are not in this repository** (see "Known gaps").
7. **Availability:** markets and date as you decide.
8. **Review and publish:** fill **Notes for certification** (text below), then **Review and publish**. Microsoft says review takes four to six weeks and often needs several submissions, and that only a limited number of MCP submissions are processed during the preview: Microsoft contacts you if one is picked up.

## Notes for certification (paste per product, fill the bracketed parts)

```
This package registers the remote MCP server <MCP URL> for <Product>, run by Devino Solutions. Transport: Streamable HTTP over HTTPS. Authorization: OAuth 2.1 with dynamic client registration (manifest uses authorization type AzureKeyVault, referenceId DCRBasedAuthorization, no client ID or secret needed). The authorization server accepts the Microsoft redirect URI https://teams.microsoft.com/api/platform/v1.0/oAuthRedirect [owner: confirm per product before submitting].
To test: install the package in a Microsoft 365 tenant with Copilot, open Copilot chat, enable <Product>, and ask: <one of the "Ask Copilot to" prompts from LISTINGS.md>. The first call opens the <Product> sign-in and consent screen.
Reviewer account: [owner pastes the reviewer test account for this product here, or states that a free self-signup account works]. Reviewer accounts are owner-provided; nobody creates demo accounts for this.
The tool file lists the tools the server returns from tools/list. Destructive operations ask for a one-time confirmation before they run.
Support: <support URL>. Privacy: <privacy URL>. Terms: <terms URL>.
```

## What needs a Microsoft 365 tenant with Copilot and custom app upload (not verified by the build)

- Installing the zip: Teams admin center must show Custom App Upload Enabled and Copilot Access Enabled for the test account, or use the Microsoft 365 Agents Toolkit / `atk install`.
- Package validation rules and test cases: `atk validate --package-file <zip>` and Teams Developer Portal "app package validation" call Microsoft services and need a Microsoft 365 sign-in (the build ran only the offline manifest schema check). `wiqd plugin validate` also needs the owner to accept the WIQD EULA (https://aka.ms/wiqd/eula).
- The OAuth round trip from Copilot: dynamic client registration using Microsoft's redirect URI and the server's PKCE-only authorization (see risks).
- Prompts returning real results in Copilot chat (Teams, Outlook, Copilot app), latency (agent store guidance: 99 percent of responses within 9 seconds) and availability evidence.
- The Partner Center Packages page manifest check (step 4) runs only inside Partner Center.

## Held back (not built, `build` is false in `products.json`)

The tool file must match the server's `tools/list`, and for these four it could not be read. To release one: read `tools/list` with an authorized client, put the tools and `toolsSource` in its `products.json` entry, set `build` to true, run `python scripts/gen_m365_agents.py`.

- **Videofy:** one tool per operation, `tools/list` needs a sign-in, no public source lists it.
- **Statify:** `tools/list` needs a sign-in (401) and no client session could read it. The README says Code Mode, which was not trusted.
- **uNotes:** `tools/list` needs a sign-in (401). The server exposes many direct tools (for example `get_document`), not the Code Mode pair its README describes, and the definitions could not be exported without hand copying.
- **upAPI:** same: direct tools such as `call_op` and `search_ops`, not the Code Mode pair. 401 without a sign-in.

## Before upload gate: PKCE

Microsoft's certification FAQ says PKCE is not supported, while our authorization servers advertise `S256` only. Try the OAuth round trip from Copilot in a tenant before submitting any package. Smallest fix if it fails: make `code_challenge` optional for clients registered with `token_endpoint_auth_method=client_secret_*` and keep it required for `none`.

## Known gaps and risks

- **Screenshots:** the Teams store requires listing screenshots; none were made because they need a working install in a tenant.
- **Tool file sources** are recorded per product in `products.json` (`toolsSource`): demofy, dodomain, shorty and voicelabs from an unauthenticated live `tools/list` on 2026-12-23; uptimely, bioflow, caly, getitdone, notifly, postify, pubfly, safemeet, sendly, snapvisor, superbooks and marka from the tool definitions an authenticated client session shows. Microsoft asks that the packaged definitions stay consistent with the server, so re-read `tools/list` for any product before submitting it.
- **PKCE:** Microsoft's FAQ says "PKCE is not supported" for certification, while every product's authorization server advertises S256 PKCE only. Whether Microsoft's DCR flow completes against these servers must be tried in a tenant.
- **Manifest example conflicts:** the certification page's example manifest uses `"version": "1.30"` and `developer.contactInfo`; Microsoft's v1.30 JSON schema uses `manifestVersion: "1.30"`, a semver `version`, and has no `contactInfo`. The packages follow the schema. The offline v1.30 schema check passed via `atk validate --manifest-file`; package-level validation (`--package-file`, Developer Portal rules) needs a Microsoft 365 sign-in and was not run.
- **Policy fit:** Microsoft's store rules reject content unsuitable for the workplace and require productivity value. SafeMeet (anonymous chat with strangers) is likely to be rejected; uNotes (student study material) and Marka (consumer marketplace) may be questioned. Decide before submitting.
- Tool descriptions are the servers' own text. Microsoft's agent guidelines forbid instructional phrases (for example "call this first") in descriptions; if review flags them, the fix is in the product server, then re-read `tools/list`.
- Categories and search keyword limits are from memory of the Partner Center form, not from a published list.
