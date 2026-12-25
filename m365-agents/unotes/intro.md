# uNotes

University course materials: search past exams, assignments, lab reports and lecture notes, plus your uNotes flashcards and quizzes.

## What you can ask Copilot

- Search for past exams for my course.
- Show my flashcard sets and quizzes.
- Find lecture notes on a topic.

## Connect

- Server: `https://unotes.net/api/mcp` (Streamable HTTP, OAuth 2.1 with dynamic client registration).
- The first time Copilot calls the server, the uNotes sign-in and consent screen opens in your browser. Sign in to your own account and choose what Copilot may do.
- Tools in this package: `find_documents`, `get_document`, `list_connections`, `list_my_flashcards`, `list_my_quizzes`, `list_schools_courses`, `list_sign_in_methods`, `search_library`, `billing_status`, `calculate_final_grade`, `calculate_gpa`, `export_flashcard_set`, `export_quiz`, `find_similar_documents`, `get_audio_overview`, `get_card_states`, `get_chat_thread`, `get_comment`, `get_course`, `get_document_content`, `get_document_download`, `get_document_metadata`, `get_due_cards`, `get_flashcard_set`, `get_import_status`, `get_lecture`, `get_lecture_audio`, `get_mind_map`, `get_profile`, `get_quiz`, `get_quiz_job`, `get_quota_status`, `get_referral_summary`, `get_school`, `get_study_streak`, `get_upload_job`, `list_api_keys`, `list_chat_threads`, `list_course_documents`, `list_favorites`, `list_flashcard_sets`, `list_granted_scopes`, `list_lecture_shares`, `list_lectures`, `list_my_comments`, `list_my_courses_schools`, `list_my_documents`, `list_my_recent_materials`, `list_notifications`, `list_plans`, `list_quizzes`, `list_support_tickets`, `request_scopes`.

## Known issues and limitations

- You need an account with uNotes (https://unotes.net). Copilot can only do what that account and the access you approve allow.
- The server decides which operations your sign-in reaches, so the operations Copilot sees can differ from one user to another.
- Your organisation's Microsoft 365 administrator must allow the connector before you can use it.

## Support and legal

- Support: https://unotes.net/support
- Privacy policy: https://unotes.net/privacy
- Terms of use: https://unotes.net/terms
- Publisher: Devino Solutions (https://devino.ca)
