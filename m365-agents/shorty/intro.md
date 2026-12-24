# Shorty

Video summaries and transcripts: summarize and transcribe videos, audio files, documents and web pages with Shorty.

## What you can ask Copilot

- Summarize this YouTube video.
- Transcribe this podcast episode.
- Add subtitles to this video.
- Search my library of past summaries and transcripts.

## Connect

- Server: `https://aishorty.com/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the Shorty sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with Shorty (https://aishorty.com). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://aishorty.com/support
- Privacy policy: https://aishorty.com/privacy
- Terms of use: https://aishorty.com/terms
- Publisher: Devino Solutions (https://devino.ca)
