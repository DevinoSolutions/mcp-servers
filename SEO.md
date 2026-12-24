# Marketplace SEO notes

What each marketplace reads when people search, the limits, and the primary term chosen per product, so later edits keep to it.
Checked 2026-12-24. VERIFIED = read from the primary source or measured against the live API; INFERRED = deduced, not stated by the source.
Enforced by `scripts/test_marketplace_seo.py` (run `python -m unittest scripts/test_marketplace_seo.py`; there is no CI in this repository).

## House rules for every surface

- Lead the first line with the category term people type (the primary term below), then the concrete things the tools do.
- Reuse the product's existing wording; do not add a capability that the product's skills, README, tool list or live registry description does not show.
- No superlatives or unverifiable claims, no competitor names, no pricing wording, no Microsoft product names in app names. Privacy, terms and data-handling statements are not touched by SEO edits.
- Source of truth: `.cursor-plugin/marketplace.json` + `<slug>/.cursor-plugin/plugin.json` (Cursor), `m365-agents/products.json` (Microsoft; `python scripts/gen_m365_agents.py` regenerates packages and `m365-agents/LISTINGS.md`), `registry/registry-copy.json` (registry; `python scripts/gen_registry_copy.py` renders `registry/REGISTRY_COPY.md`), `seo-terms.json` (terms).
- `install-links.json`, `.grok-plugin`, `.mcp.json` and `copilot-plugins/` are generated from the Cursor manifests (`gen_install_links.py`, `gen_grok_plugins.py`, `gen_copilot_plugins.py`); regenerate them after any Cursor description change. `gen_copilot_plugins.py` takes the description, version and keywords of its ten generated packages (bioflow, demofy, marka, pubfly, safemeet, shorty, statify, unotes, videofy, voicelabs) from the Cursor manifest, so those three surfaces carry the same copy; the ten hand-written Copilot CLI packages keep their own copy. The Microsoft `connectorDescription` must equal the `install-links.json` description, which is the Cursor marketplace description.
- Product names use the spelling on the product's own site. DoDomain is written "DoDomain" (page title, `og:site_name`, `application-name` and JSON-LD on dodomain.io, checked 2026-12-24), not "doDomain".

## Cursor (cursor.com/marketplace)

| Claim | Status | Source |
|---|---|---|
| Plugin format is `.cursor-plugin/plugin.json` plus `.cursor-plugin/marketplace.json`; `description` is "Brief plugin description", `keywords` are "Tags for discovery and categorization"; marketplace entries also take `category`, `tags`; manifest values take precedence over the marketplace entry | VERIFIED | https://cursor.com/docs/reference/plugins |
| No length limit is documented for description or keywords | VERIFIED (absence). We cap description at 200 characters; live listings have median 137, 90th percentile 326, maximum 801 (950 plugins measured) | https://cursor.com/marketplace |
| Search is a case-insensitive substring filter (spaces and hyphens normalised) over display name, name, publisher, description, tags, keywords, and the names and descriptions of the plugin's skills, MCP servers, subagents, commands, hooks and rules. No relevance ranking is visible in the page code | VERIFIED (page bundle) | https://cursor.com/marketplace |
| Cards are grouped by Cursor-curated categories (Developer Tools, Productivity, Marketing, Finance, Observability, Communication, Design & Media and others), assigned by Cursor, not read from our `category` | VERIFIED (listing data); our `category` is a hint only: INFERRED | https://cursor.com/marketplace |
| Plugins without `displayName` show their lowercase name on the card; real plugins set `displayName` | INFERRED, so every manifest now sets it | https://cursor.com/marketplace |
| Skill names and descriptions are searchable, so keep each skill description keyword-led | VERIFIED (search code) | https://cursor.com/marketplace |

Rules we enforce: description 40 to 200 characters and leads with the primary term; 4 to 10 kebab-case keywords including the plugin name; 1 to 5 tags; marketplace entry equals the plugin manifest; every product has a plugin folder and a marketplace entry (20 of 20 since Pubfly was added; Marka and SafeMeet already had folders but were not listed) and the plugin's MCP URL equals the product's Microsoft 365 `mcpUrl`.

## Microsoft 365 Copilot (Partner Center, "Apps and agents for Microsoft 365 and Copilot")

| Claim | Status | Source |
|---|---|---|
| Manifest `description.short` is at most 80 characters and `description.full` at most 4000; they must differ, the short one must not be repeated in the long one and must not contain another app name | VERIFIED | https://learn.microsoft.com/en-us/microsoft-365/extensibility/schema/root-description |
| Short description: one sentence, key information first, include keywords customers search, do not repeat the app name, do not use the word "app", no instructional phrases, no marketing language, no superlatives ("#1, amazing, best"), no URLs, no emoji | VERIFIED | https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/appsource/prepare/teams-store-validation-guidelines and .../review-copilot-validation-guidelines |
| Long description: about 1000 characters recommended, at most 500 words, active voice, up to three benefits; for agents it must say it works with Microsoft 365 Copilot and give at least one example prompt; no unverified claims ("best, top, ranked"), no comparison with other offers, no "powered by" or "certified for" without certification; say "Microsoft 365", not "Office 365" or "MS" | VERIFIED | same two guideline pages |
| Search: "Include keywords that customers might search for"; the Office.com search engine picks up popular search keywords from the listing; summary shows up to 100 characters in search results and the key message belongs in the first 30; ratings and reviews improve placement | VERIFIED | https://learn.microsoft.com/en-us/partner-center/marketplace-offers/create-effective-office-store-listings and https://learn.microsoft.com/en-us/legal/marketplace/certification-policies (100.1.2) |
| At most two categories (policy 100.2.1); keywords must relate to the offer and supported Microsoft products, no competitor names, and the app's name or categories should not be repeated as keywords (100.2.2) | VERIFIED. The submission guide says up to three categories; we follow the stricter two | https://learn.microsoft.com/en-us/legal/marketplace/certification-policies and .../marketplace-offers/add-in-submission-guide |
| Listing fields via the ingestion API: title, `searchResultSummary`, description, `searchKeywords` (array of strings) and screenshot assets with a `friendlyName`; no caption field is documented | VERIFIED | https://learn.microsoft.com/en-us/partner-center/marketplace-offers/product-ingestion-microsoft-365-copilot-app |
| Number and length limit of search keywords for these offers | NOT FOUND in the docs (only Business Central documents a limit of 3). We keep 5 or fewer, 40 characters each | unverified |
| The category list is only shown inside Partner Center; ids such as `productivity` appear in the schema | VERIFIED | https://schema.mp.microsoft.com/schema/listing/2026-11-01 |

Rules we enforce: short description at most 80 characters, ASCII, one sentence ending in a full stop, no URL, no word "app" anywhere (not even in "App Store"), no product name, leads with the primary term (for Pubfly, whose primary term is "app store releases", with "store releases"); long description at most 4000 characters and 500 words, leads with the primary term, names Microsoft 365 Copilot and lists example prompts; the example prompts, the connector description and the long-description body are scanned for superlatives, pricing words and competitor names; 2 to 5 keywords; at most 2 categories; the four held-back products (videofy, statify, unotes, upapi) stay `build: false`.

Legal wording is pinned: `scripts/legal_snapshot.json` holds, per built package, the manifest `developer` block (name, website, privacy and terms URLs) and the long-description tail from "How it works" to the end (support, privacy and terms lines), with the product name written as `{name}`. `scripts/test_marketplace_seo.py` fails when either changes, so SEO copy edits cannot alter legal text unnoticed. Change the snapshot only in a commit that says the legal wording is meant to change.

Screenshot captions (one line per shot, under 100 characters, only what is visible) live in `products.json` as `screenshotCaptions` and are printed in `m365-agents/LISTINGS.md`. Partner Center has no documented caption field, so paste them into whatever caption or alt-text box the portal offers. The screenshots themselves stay outside the repository. Several show promotional banners; check them against the "no unverified claims" rule before upload.

## Official MCP Registry and GitHub MCP registry

| Claim | Status | Source |
|---|---|---|
| `server.json`: `description` 1 to 100 characters ("should focus on capabilities"), `title` 1 to 100, `name` reverse-DNS up to 200 characters | VERIFIED | https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json |
| `GET /v0/servers?search=` is a case-insensitive substring match on the server **name only**: a term that appears only in a description or title returns nothing, and a term in the name returns the server | VERIFIED (measured with description-only, title-only and name terms) | https://registry.modelcontextprotocol.io/v0/servers?search=uptime |
| Registry names are tied to the publisher's domain (or GitHub account) and cannot change without that key, so title and description are the editable copy; they appear on cards and in clients | VERIFIED (name format); display use INFERRED | schema above |
| The GitHub MCP registry API ignores `search`, `q` and `query` (the same first page comes back for every term); entries carry name, description, repository and, from GitHub, topics and readme | VERIFIED | https://api.mcp.github.com/v0/servers |
| How github.com/mcp ranks and filters is not documented | NOT VERIFIED. Topics and the README of the linked repository are the likely inputs: INFERRED | https://github.com/mcp |
| GitHub topics: lowercase letters, numbers and hyphens, 50 characters or less, at most 20 per repository | VERIFIED | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics |

Rules we enforce: proposed description and title 1 to 100 characters, led by the primary term; topics kebab-case. Nothing in `registry/` is published; each entry is republished by the product's own repo with its own key. SafeMeet has no registry entry yet.

## Primary and secondary search terms per product

First term is the one the first line leads with. The rest are the words people type that the keyword fields and descriptions also cover.

| Product | Primary term | Other terms |
|---|---|---|
| bioflow | link in bio | bio page; bio link; page analytics; signups |
| caly | meeting scheduling | scheduling; meeting scheduler; booking; calendar availability; book meetings |
| demofy | product demo video | product demo; demo video; narrated demo; screen recording; sales demo |
| dodomain | custom domain | dns setup; domain verification; ssl certificates; SSL certificate |
| getitdone | task management | tasks; project management; to do list; project tracking; team tasks |
| marka | online marketplace | marketplace listings; online selling; order management; shipping; resale |
| notifly | notification workflows | notifications; email; sms; email and SMS; push notifications |
| postify | social media scheduling | social media; social media scheduler; content calendar; schedule posts; LinkedIn |
| pubfly | app store releases | app store release; Google Play Console; App Store Connect; TestFlight; store listing |
| safemeet | anonymous text chat | anonymous chat; text chat; one to one chat; report and block; meet people |
| sendly | transactional email | email campaigns; email marketing; contacts; contacts and lists; segments |
| shorty | video summaries | video summary; summarizer; transcription; youtube summarizer |
| snapvisor | visual regression testing | visual regression; visual testing; screenshot diffs; ui testing; build review |
| statify (held back) | app store analytics | app reviews; keyword ranking; google play; App Store |
| superbooks | bookkeeping | invoices; accounting; expense tracking; business finances; financial reports |
| unotes (held back) | course materials | past exams; study notes; flashcards; university |
| upapi (held back) | api gateway | api catalog; api key; integrations |
| uptimely | uptime monitoring | website monitoring; incident management; status page; alerts |
| videofy (held back) | marketing video | video generator; video generation; ugc |
| voicelabs | text to speech | voice cloning; transcription; speech generation; voiceover |

## Not verified

AppSource top listings per term were not browsed; the Partner Center search keyword limit; whether Cursor ingests manifest `keywords` and `category` into its own listing record (the search code reads them, the listing data we saw does not carry them); GitHub's own MCP search behaviour; which repository holds each product's `server.json`.
