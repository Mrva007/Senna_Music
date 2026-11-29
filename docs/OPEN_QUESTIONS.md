# Senna Music — Open Questions

Only implementation details that are genuinely unresolved remain here. Accepted product behaviour is recorded in DECISIONS.md and the relevant specifications. Do not reopen accepted decisions.

| # | Topic | Status | Notes |
|---:|---|---|---|
| 1 | YouTube and Spotify authenticated-session mechanism | Technical implementation | User sign-in/session support is accepted. Select the most reliable practical browser-cookie/session handoff or supported login flow. Never store account passwords in plaintext. |
| 2 | Provider-specific search and download validation | Windows end-to-end validation | Search and download adapters are implemented. Verify real search reliability, URL extraction, authentication needs, rate limits, source restrictions, and which results can be processed by the shared downloader. |
| 3 | Spotify matching and manual alternative resolution | Technical validation | Spotify metadata lookup and matching-source resolution use spotDL. Validate match quality and implement/verify the accepted manual Find Alternative workflow without merging source records or starting downloads automatically. |
| 4 | Exact download quality/bitrate levels | Product detail | Default quality is configured in Settings. Confirm the available quality levels and source-specific limits; there is no per-download quality override. |
| 5 | Remaining GUI visual details | Deferred polish | Lucide Icons is the accepted icon family and has been integrated. Exact dimensions, visual tokens, and precise responsive breakpoints remain to be checked against the GUI specification. |
| 6 | In-app source-link browser behaviour | Implementation detail | The accepted behaviour allows opening a source link externally or inside the app. Choose a practical implementation that does not block the first release. |
| 7 | CLI command surface | Deferred | CLI must use the same Core and permission system. Define commands after the main GUI workflows are validated. |
| 8 | Windows packaging and distribution | V1 release task | Choose a repeatable packaging method and produce an installable/testable Windows build. |
| 9 | Backup and recovery | Deferred | Define backup scope and restore workflow after the core local data model is stable. |
| 10 | Automatic updates | Deferred | Choose an update mechanism after the first testable Windows release. |
| 11 | Search-history item actions | Deferred detail | Last 20 queries and immediate Clear History behaviour are accepted. Individual history-item deletion and click behaviour can be finalized during implementation if needed. |
| 12 | Windows end-to-end validation | V1 release task | Automated pytest/Ruff CI is in place. Validate Qt playback, provider sessions, real downloads, FFmpeg conversion, queue recovery, lyrics synchronization, and complete GUI workflows on the owner's Windows computer. |

## Resolution rule

When an item is resolved:
1. Record the decision in [DECISIONS.md](DECISIONS.md).
2. Update the relevant specification.
3. Update [PROJECT_STATUS.md](PROJECT_STATUS.md).
4. Remove or mark the item resolved here.

Do not create a new document when an existing specification can be updated.
