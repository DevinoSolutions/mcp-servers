# uNotes plugin for GitHub Copilot CLI

Search a library of university course materials (past exams, assignments, lab reports, lecture notes) and your uNotes flashcards and quizzes.

The plugin adds the hosted uNotes MCP server (`https://unotes.net/api/mcp`, Streamable HTTP) to Copilot CLI, plus 3 skills for common tasks. Nothing runs locally and there is no API key to configure.

## Requirements

- GitHub Copilot CLI.
- A uNotes account (https://unotes.net). uNotes is a hosted service run by Devino Solutions, which also maintains this plugin.

## Setup

1. Add the Devino marketplace once, then install the plugin:

   ```shell
   copilot plugin marketplace add DevinoSolutions/mcp-servers
   copilot plugin install unotes@devino
   ```

   Or straight from this repository: `copilot plugin install DevinoSolutions/mcp-servers:copilot-plugins/unotes`.

2. Start Copilot CLI and ask for something that uses uNotes. The first call opens a browser window on the uNotes sign-in and consent screen (OAuth 2.1 with PKCE and dynamic client registration), where you choose what the agent may do. If the server later shows `needs-auth`, run `/mcp auth unotes`.
3. Run `/mcp show unotes` to check the connection and see its tools.

## How the tools appear

The server runs in Code Mode: `tools/list` shows `search_tools` and `execute_typescript`. The assistant calls `search_tools` to see the uNotes operations your sign-in reached, then runs them inside `execute_typescript` as `external_<name>` functions. Every call keeps the same scopes, confirmations and audit log as a direct call. An operation whose scope you did not grant is never declared.

## Skills

- `building-study-guides`: Turns one or more uNotes documents into a study guide, summary, cheat sheet, or practice questions in the chat, and quizzes the user on them.
- `planning-revision`: Builds a revision plan from the user's uNotes flashcard decks, quizzes, study streak, and monthly quota.
- `researching-course-material`: Searches the uNotes study library for course material such as past exams, assignments, lab reports, and lecture notes, and answers questions from the documents with each source named.

## Limitations

- It needs network access to unotes.net and a signed-in uNotes account. There is no offline or self-hosted mode.
- The agent can only use the operations whose scopes you approved. To change them, revoke the connection in uNotes and run `/mcp auth unotes` to sign in again.
- Calls act on your real uNotes data. The included skills ask before any step that sends, publishes or changes something; other prompts should do the same.

## Links

- Privacy policy: https://unotes.net/privacy
- Terms: https://unotes.net/terms
- Support: https://unotes.net/support

Maintained by [Devino Solutions](https://devino.ca). MIT licensed.
