---
name: finding-marka-listings
description: "Searches Marka for items to buy: keyword and price-range search, full details of one listing, the seller's public profile, the category list, saved searches and favourites. Use when the user asks 'search Marka for a chair', 'anything under $200', 'show me that listing', 'who is selling this', 'save this search' or 'add it to my favourites'. Read-only except for saving a search or a favourite, which only touch the user's own lists, and reporting a listing, which the user must ask for."
---

# Marka: finding listings

Answer "what is for sale on Marka" from live listings, and show the user enough to decide.

## Connecting and calling the tools

Every tool in this skill comes from the `marka` MCP server, the Marka connector, and is written here as `marka:<tool>`.

- **Tools listed by name:** call them directly, for example `marka:search_listings`.
- **Only `marka:search_tools` and `marka:execute_typescript` listed (Code Mode, the default):** call `marka:search_tools` first, then call each tool inside `marka:execute_typescript` as `external_<tool>` (for example `external_search_listings`); the program must `return` its result. A failed call throws inside the program, and a program that throws comes back as `success: false`, so check `success`.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `marka` tools at all:** Marka is not connected yet. Install the Marka plugin for Copilot CLI, which adds the server; it signs in with OAuth on first use (run `/mcp auth marka` to sign in again).

## Tools you will use

- `marka:search_listings`: active listings by `query` (keywords, required; an empty string browses everything) with optional `minPrice` and `maxPrice` in minor units (cents) and a `limit` (default 12).
- `marka:get_listing`: the full public details of one active listing by `id`, including its seller's id and name.
- `marka:get_seller_info`: a seller's public profile (name, avatar) and how many active listings they have, from a `sellerId` or a `listingId`.
- `marka:list_categories`: the complete set of active categories in one call. Call it once.
- `marka:save_search` and `marka:list_saved_searches`: save a search for later (`q`, optional `city`, `pickup`, `shipping`, and `maxPrice` in dollars here) and list the saved ones.
- `marka:favourite_listing`, `marka:unfavourite_listing` and `marka:list_favourites`: the user's saved items.
- `marka:report_listing`: reports someone else's listing to Marka moderation (`listingId`; `reason` is one of `prohibited`, `counterfeit`, `spam`, `misleading`, `other`; optional `note`).

## Workflow

1. Turn the request into a `query` and a price range. Prices go in as cents: "under $200" is `query: ""` with `maxPrice: 20000`. State the currency you assumed if the user did not.
2. Call `marka:search_listings`. Show a short list (title, price, location or fulfilment options) and say how many came back. Do not invent fields the result does not contain.
3. When the user picks one, call `marka:get_listing`, and `marka:get_seller_info` if they ask about the seller.
4. Offer next steps only on request: save the search, favourite the item, or report a listing that looks wrong with `marka:report_listing`. Report only after the user's explicit yes, with the reason and note in their own words; never choose them.
5. Buying is outside this skill: do not call `marka:create_order` or `marka:checkout_order` from here; say that it needs the user's decision on pickup or shipping and payment.

## Rules

- Report only what the tools returned. Never make up listings, prices or availability.
- Saving a search or a favourite changes only the user's own lists; do it only when asked.
- Do not repeat a seller's or buyer's personal details beyond what the task needs.
