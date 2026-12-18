---
name: creating-marka-listings
description: "Drafts a Marka listing for the user's approval, edits the draft, and publishes it only after an explicit yes. Use when the user says 'draft a listing for my camera', 'sell this on Marka', 'change the price on my draft', 'publish my listing' or 'take my listing off the market'. Creating a draft is safe; publishing makes the item visible and buyable, so it always confirms first."
---

# Marka: creating listings

Take an item from description to a draft the seller has approved, then publish it once they agree.

## Connecting and calling the tools

Every tool in this skill comes from the `marka` MCP server, the Marka connector, and is written here as `marka:<tool>`.

- **Tools listed by name:** call them directly, for example `marka:create_listing_draft`.
- **Only `marka:search_tools` and `marka:execute_typescript` listed (Code Mode, the default):** call `marka:search_tools` first, then call each tool inside `marka:execute_typescript` as `external_<tool>` (for example `external_create_listing_draft`); the program must `return` its result. Check `success`, not the call status.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `marka` tools at all:** Marka is not connected yet. Install the Marka plugin for Copilot CLI, which adds the server; it signs in with OAuth on first use (run `/mcp auth marka` to sign in again).

A destructive call such as `publish_listing` or `pause_listing` first returns a `confirmToken`. Tell the user exactly what will happen, and only after they agree repeat the same call with the same arguments plus that token, in a new call.

## Tools you will use

- `marka:get_profile` and `marka:billing_status`: the signed-in account, whether its email is confirmed, its plan and limits (free plans hold 50 active listings).
- `marka:list_categories`: the active categories. A draft needs a lowercase slash-delimited `categoryPath` such as `electronics/cameras`, never an external marketplace's numeric id.
- `marka:create_listing_draft`: creates a DRAFT for the seller. Price is in minor units (cents); `condition` is one of `new`, `refurbished`, `like_new`, `good`, `fair`, `for_parts`; fulfilment and payment are set with the pickup, shipping, direct and checkout switches; public image URLs go in `imageUrls`.
- `marka:update_listing_draft`: changes fields on a draft by `draftId`.
- `marka:publish_listing`: makes the draft visible and buyable. Needs a confirmed account email, pickup or shipping, direct or checkout payment, available stock, and for checkout completed Stripe onboarding; a refusal names what is missing.
- `marka:pause_listing`: takes an active listing off the market without deleting it.
- `marka:resend_verification_email` and `marka:get_connect_links` (provider `stripe`): finish the email and card-payment prerequisites.

## Workflow

1. Gather the details from the user: title, description, price and currency, condition, category, photos (public URLs), and how the buyer can get it (pickup, shipping) and pay (direct with the seller, or card checkout). Ask for what is missing; do not guess prices or condition.
2. Call `marka:list_categories` once and choose the closest `categoryPath`; confirm it with the user if more than one fits.
3. Show the draft in words and wait for the seller's approval. After they approve, call `marka:create_listing_draft` immediately with the agreed values; do not restate the listing instead of creating it.
4. Keep the id that `marka:create_listing_draft` returned. Pass it as `draftId` to `marka:update_listing_draft` and as `listingId` to `marka:publish_listing` and `marka:pause_listing`; if it is unclear which id belongs to which listing, read it back with `marka:list_my_listings`. Make requested changes with `marka:update_listing_draft`, then show the result.
5. To publish, tell the user the title, price and how it can be bought, and get an explicit yes. Then call `marka:publish_listing` with the confirmation step. If it is refused, report what is missing and offer the fix that tools can do (resend the confirmation email, finish Stripe onboarding). No tool sets stock: if the refusal says stock is missing, tell the user to set it in Marka itself, and never claim the agent can add it.
6. To pause: name the listing, get an explicit yes, then call `marka:pause_listing` with its confirmation step.
7. Report the outcome: the listing id and status.

## Rules

- Never publish without the seller's explicit yes on title, price and how it can be bought.
- Never invent specifications, brands, origin countries or photos; use only what the user gave.
- Ask the user for choices only they can make, such as the price and the pickup or shipping options.
