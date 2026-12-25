# upAPI

API gateway: call a catalog of ready-to-use APIs through one upAPI account and key, without signing up for each upstream service.

## What you can ask Copilot

- Find an API in the upAPI catalog for this task.
- Call that API and return the result.
- Show my upAPI usage.

## Connect

- Server: `https://app.upapi.io/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the upAPI sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `call_op`, `connect_platform`, `github_repo_get`, `search_ops`, `web_search_post`, `accept_invitation`, `assign_operation_to_product`, `billing_status`, `change_password`, `check_platform_account`, `complete_onboarding`, `create_api_key`, `create_product`, `create_support_ticket`, `create_upload_url`, `create_user_api`, `delete_account`, `delete_hosted_function`, `delete_product`, `delete_user_api`, `deploy_hosted_function`, `disconnect`, `disconnect_platform_account`, `export_data`, `get_account_summary`, `get_connect_links`, `get_hosted_function`, `get_profile`, `get_proxy_config`, `get_referral`, `get_usage`, `invite_member`, `list_api_keys`, `list_call_logs`, `list_connections`, `list_granted_scopes`, `list_hosted_functions`, `list_invites`, `list_members`, `list_plans`, `list_platform_accounts`, `list_products`, `list_support_tickets`, `list_user_apis`, `manage_subscription`, `register_push_token`, `remove_member`, `remove_push_token`, `request_scopes`, `revoke_api_key`, `revoke_invite`, `rotate_api_key`, `set_proxy_config`, `test_proxy_config`, `update_hosted_function`, `update_member_role`, `update_notification_prefs`, `update_product`, `update_profile`, `update_referral_ui_state`, `update_user_api`, `update_workspace`, `upgrade_plan`.

## Known issues and limitations

- You need an account with upAPI (https://upapi.io). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://app.upapi.io/support or support@upapi.io
- Privacy policy: https://upapi.io/privacy
- Terms of use: https://upapi.io/terms
- Publisher: Devino Solutions (https://devino.ca)
