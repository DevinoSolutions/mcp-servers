# VoiceLabs

Text to speech: generate speech from text in your voices, clone voices and transcribe audio with VoiceLabs.

## What you can ask Copilot

- Read this text aloud in my voice.
- Transcribe this audio file.
- List my saved voice profiles.

## Connect

- Server: `https://app.voicelabs.now/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the VoiceLabs sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `list_voice_profiles`, `list_captures`, `get_generation`, `ensure_voice_profile`, `speak`, `cancel_generation`, `transcribe`, `clone_voice_profile`, `billing_status`, `list_plans`, `upgrade_plan`, `manage_subscription`, `get_profile`, `update_profile`, `update_notification_prefs`, `export_data`, `delete_account`, `create_support_ticket`, `list_support_tickets`, `report_content`, `list_connections`, `get_connect_links`, `disconnect`, `reverify`, `list_api_keys`, `create_api_key`, `rotate_api_key`, `revoke_api_key`, `list_granted_scopes`, `request_scopes`, `delete_voice_profile`, `delete_capture`, `get_referral_summary`, `set_api_key_ceiling`, `search_tools`, `execute_typescript`.

## Known issues and limitations

- You need an account with VoiceLabs (https://voicelabs.now). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://voicelabs.now/support
- Privacy policy: https://voicelabs.now/privacy
- Terms of use: https://voicelabs.now/terms
- Publisher: Devino Solutions (https://devino.ca)
