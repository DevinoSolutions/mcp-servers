---
name: managing-marka-orders
description: "Reviews the user's Marka orders as seller or buyer: lists orders by status, reads one order and its chat, and, only when the user says so, accepts or cancels an order or answers the buyer. Use when the user asks 'list my Marka orders', 'what orders are waiting', 'show order details', 'what did the buyer write' or 'accept this order'. Reads first; every change waits for the user's yes."
---

# Marka: managing orders

Give the seller (or buyer) a clear picture of their orders, and act on one only when told to.

## Connecting and calling the tools

Every tool in this skill comes from the `marka` MCP server, the Marka connector, and is written here as `marka:<tool>`.

- **Tools listed by name:** call them directly, for example `marka:list_orders`.
- **Only `marka:search_tools` and `marka:execute_typescript` listed (Code Mode, the default):** call `marka:search_tools` first, then call each tool inside `marka:execute_typescript` as `external_<tool>` (for example `external_list_orders`); the program must `return` its result. Check `success`, not the call status.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `marka` tools at all:** Marka is not connected yet. Install the Marka plugin for Copilot CLI, which adds the server; it signs in with OAuth on first use (run `/mcp auth marka` to sign in again).

A destructive call such as `cancel_order` first returns a `confirmToken`. Tell the user exactly what will happen, and only after they agree repeat the same call with the same arguments plus that token, in a new call.

## Tools you will use

- `marka:list_orders`: orders on the user's listings (`role: "seller"`, the default) or orders they bought (`role: "buyer"`), newest first, with optional `status`, `limit` and `offset`. Seller orders include the buyer's shipping details: do not repeat them beyond what the task needs.
- `marka:get_order`: one order the user is the seller or buyer of.
- `marka:get_order_messages`: the chat history of an order. It marks the thread read.
- `marka:send_order_message`: sends a message in the order's chat, exactly as written.
- `marka:accept_order`: the seller accepts an order; the buyer is notified.
- `marka:cancel_order`: the seller cancels an order that has not been accepted yet (needs the confirmation step).
- `marka:track_shipment`: tracking status by `trackingNumber` or `providerShipmentId` (pass at least one).

## Workflow

1. Call `marka:list_orders` for the role the user means, filtered by the status they name. Summarise count, status and amounts; mention which look like they need the seller's attention.
2. For detail, call `marka:get_order`. Read the chat with `marka:get_order_messages` only when the user asks what the buyer wrote, and say that this marks the thread read.
3. To accept an order, name the order and buyer and wait for the user's yes, then call `marka:accept_order`.
4. To cancel, tell the user exactly which order will be cancelled and that it cannot be undone, get their yes and the reason, then call `marka:cancel_order` with the confirmation step.
5. To message the buyer, show the exact text and send it with `marka:send_order_message` only after the user approves it.

## Rules

- Shipping labels, pickup scheduling, and handover codes are decisions that cost money or touch the other party; do them only when the user asks, ask them for the courier, addresses, times and codes, and never use placeholders.
- Any other tool that places or pays for an order, ships, confirms delivery or pickup, rejects a pickup, submits a review or changes checkout policy (`create_order`, `checkout_order`, `confirm_delivery`, `pack_order`, `dispatch_shipment`, `submit_review`, `reject_pickup`, `update_checkout_policy`): state exactly what it will do and get an explicit yes first.
- Report only what the tools returned.
- Keep buyers' personal details out of your answers beyond what the task needs.
