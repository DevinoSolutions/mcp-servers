# uNotes

Search a library of university course materials (past exams, assignments, lab reports, lecture notes) and your uNotes flashcards and quizzes.

## What you can ask Copilot

- Search for past exams for my course.
- Show my flashcard sets and quizzes.
- Find lecture notes on a topic.

## Connect

- Server: `https://unotes.net/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the uNotes sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with uNotes (https://unotes.net). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://unotes.net/support
- Privacy policy: https://unotes.net/privacy
- Terms of use: https://unotes.net/terms
- Publisher: Devino Solutions (https://devino.ca)
