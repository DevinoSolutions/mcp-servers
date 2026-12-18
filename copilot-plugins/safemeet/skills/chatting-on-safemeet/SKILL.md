---
name: chatting-on-safemeet
description: "Finds a one-to-one chat on SafeMeet, reads the conversation and sends only the messages the user asks for, then leaves the chat when asked. Use when the user says 'find me someone to chat with', 'who replied since this morning', 'read my SafeMeet chat', 'tell them I will be back in ten minutes', 'skip to the next person' or 'leave this chat'. Messages reach a real stranger and are shown to them as sent with an AI assistant, so it never writes on its own."
---

# SafeMeet: chatting

Run the user's anonymous one-to-one chats on SafeMeet: find a person, read what they said, send what the user wants sent, move on or leave.

## Connecting and calling the tools

Every tool in this skill comes from the `safemeet` MCP server, the SafeMeet connector, and is written here as `safemeet:<tool>`.

- **Tools listed by name:** call them directly, for example `safemeet:list_inbox`.
- **Only `safemeet:search_tools` and `safemeet:execute_typescript` listed (Code Mode, the default):** call `safemeet:search_tools` first, then call each tool inside `safemeet:execute_typescript` as `external_<tool>` (for example `external_list_inbox`); the program must `return` its result.
- **"Tool not found":** switch to the Code Mode route instead of retrying the direct call.
- **No `safemeet` tools at all:** SafeMeet is not connected yet. Install the SafeMeet plugin for Copilot CLI, which adds the server; it signs in with OAuth on first use (run `/mcp auth safemeet` to sign in again).

A refused call throws an Error whose message starts with its code, for example `SCOPE_MISSING:` (call `safemeet:request_scopes`) or `VALIDATION_ERROR:` (fix the named arguments).

## Tools you will use

- `safemeet:list_inbox` and `safemeet:get_inbox_row`: the user's chats, newest first, with unread state and whether each is live, ended or can be continued.
- `safemeet:get_updates`: one poll of new activity (unread counts, new chats) and the latest match request.
- `safemeet:request_match`: join the queue for a one-to-one chat, with optional `preferences`. Never fill a preference the user did not state.
- `safemeet:get_latest_match` and `safemeet:get_match_status`: whether the search has produced a `conversationId`.
- `safemeet:cancel_match`: stop looking.
- `safemeet:list_messages`: the messages of one conversation, newest page first. Each says whether it came from the user, the other person or the AI companion.
- `safemeet:send_message`: sends text in a conversation. The other person sees it labelled as sent with an AI assistant, and moderation may hold it.
- `safemeet:mark_conversation_read`: clears the unread badge for one chat.
- `safemeet:next_match`: ends the current chat and queues for a new person in one step. Skips are free.
- `safemeet:end_conversation`: leaves a chat.
- `safemeet:hand_off_from_ai`: leaves a SafeMeet AI chat (always labelled as AI) so a person can be found.

## Workflow

1. To see what is going on, call `safemeet:list_inbox` and summarise: who is live, who replied, what is unread. Do not mark anything read unless the user asks.
2. To find someone, call `safemeet:request_match` with only the preferences the user gave. The search lasts only while something polls it: call `safemeet:get_latest_match` (or `safemeet:get_updates`) every few seconds until it returns a `conversationId`, and stop polling when the user stops waiting. If the user has an open SafeMeet AI chat, ask whether to leave it with `safemeet:hand_off_from_ai`.
3. To read a chat, call `safemeet:list_messages` and report who said what, in the user's words. Keep it short.
4. To reply, send exactly the text the user approved, with `safemeet:send_message`. Draft a suggestion if asked, but wait for the user's yes before sending it.
5. To move on, use `safemeet:next_match`; to stop, `safemeet:end_conversation`. Tell the user the chat is over; both people may later vote to continue it.

## Rules

- Never send a message the user did not ask for. A chat is with a real person; do not chat on the user's behalf, role-play, or answer on a loop.
- Never choose for the user: their birthday, the 18+ confirmation, a report reason, whether to keep chatting. Ask.
- If `safemeet:request_match` or `safemeet:send_message` throws `RESTRICTED:`, the account is restricted: call `safemeet:get_appeal_status`, tell the user what it says, and point to the `staying-safe-on-safemeet` skill for an appeal. Do not retry.
- Do not pass on, guess or collect personal details about the other person.
- If the user feels unsafe or the other person is harmful, stop and use the `staying-safe-on-safemeet` skill.
