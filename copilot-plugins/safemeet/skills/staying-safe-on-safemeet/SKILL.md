---
name: staying-safe-on-safemeet
description: "Gets the user out of a SafeMeet chat and handles safety actions: leaving at once, reporting the other person, blocking them, and checking or appealing a restriction on the user's own account. Use when the user says 'get me out of this chat now', 'I feel unsafe', 'report them', 'block this person', 'why can I not chat' or 'appeal my restriction'. Reports, blocks and appeals need the user's agreement first; leaving in an emergency does not."
---

# SafeMeet: staying safe

Act quickly when a chat goes wrong, and keep every report, block and appeal in the user's own words and under their control.

## Connecting and calling the tools

Every tool in this skill comes from the `safemeet` MCP server, the SafeMeet connector, and is written here as `safemeet:<tool>`.

- **Tools listed by name:** call them directly, for example `safemeet:panic`.
- **Only `safemeet:search_tools` and `safemeet:execute_typescript` listed (Code Mode, the default):** call `safemeet:search_tools` first, then call each tool inside `safemeet:execute_typescript` as `external_<tool>` (for example `external_panic`); the program must `return` its result.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `safemeet` tools at all:** SafeMeet is not connected yet. Install the SafeMeet plugin for Copilot CLI, which adds the server; it signs in with OAuth on first use (run `/mcp auth safemeet` to sign in again).

A destructive call (`report_user`, `block_user`, `create_appeal`) first throws `CONFIRMATION_REQUIRED:` with a `confirmToken` in `next.args`. End that program, tell the user exactly what will happen, and only after they agree repeat the same call with the same arguments plus the `confirmToken` in a new call.

## Tools you will use

- `safemeet:panic`: ends the chat immediately and flags it for safety review. No confirmation step.
- `safemeet:end_conversation`: leaves a chat normally.
- `safemeet:report_user`: reports the other person and ends the chat for good. `reason` is one of `HARASSMENT`, `HATE_SPEECH`, `SEXUAL_CONTENT`, `SPAM`, `UNDERAGE`, `SELF_HARM`, `OTHER`; `details` is the user's own account.
- `safemeet:block_user`: blocks a person by `targetUserId` (from `safemeet:list_messages` or `safemeet:list_inbox`). They are never matched with the user again.
- `safemeet:get_appeal_status`: whether the user's account is restricted, until when, and the state of the latest appeal.
- `safemeet:create_appeal`: submits an appeal, reviewed against the chat transcript, at most 3 per day.
- `safemeet:report_ai_message`: flags one SafeMeet AI companion reply (`messageId`) with a `reason` of `harmful`, `inappropriate`, `misleading` or `other`. It records feedback only, and the user chooses the reason.

## Workflow

1. If the user says they feel unsafe or want out now, call `safemeet:panic` for that conversation immediately, then tell them the chat is closed. Do not ask questions first.
2. For a normal exit, use `safemeet:end_conversation`.
3. To report: ask the user which reason fits and what happened, in their words. Show them the reason and the details you will send, and that the chat ends for good. After a yes, call `safemeet:report_user` with the confirmation step above.
4. To block: confirm which person (`safemeet:list_messages` or `safemeet:list_inbox` give the id), explain that they will never be matched again and the open chat ends, then call `safemeet:block_user` with the confirmation step.
5. To flag an AI companion reply, ask the user which reason fits, then call `safemeet:report_ai_message`.
6. If the user cannot chat, call `safemeet:get_appeal_status` and explain what it says. Offer an appeal only if the user wants one, ask them for the reason in their own words, and never write the reason for them. Then call `safemeet:create_appeal` with the confirmation step.

## Rules

- Never pick a report reason, write report details or write an appeal on the user's behalf. Ask.
- Never report or block without the user's explicit yes, except the immediate exit in step 1.
- If someone is in danger or thinking of self-harm, say so plainly and point the user to local emergency services; SafeMeet is not one.
