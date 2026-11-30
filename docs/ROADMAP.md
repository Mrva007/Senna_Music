# Senna Music — Delivery Roadmap

The roadmap tracks implementation work, not a second copy of the decision log. Accepted product and GUI behaviour remains defined in the existing specifications.

## V1 — First testable Windows application

### 1. Desktop foundation
- [x] Create the implementation branch and initial Python project structure.
- [x] Add the PySide6 application entry point and main window shell.
- [x] Add the agreed navigation destinations and bottom player area.
- [x] Add SQLite persistence for settings and registered music folders.
- [x] Add Windows CI for tests and linting.
- [x] Merge the desktop foundation PR #15 and complete the initial repository foundation.

### 2. Local Music
- [x] Add and persist music folders.
- [x] Recursively scan supported audio formats and populate the library.
- [x] Read and display track metadata and damaged-file states.
- [x] Start a library scan automatically on application launch and periodically rescan registered folders in the background.
- [x] Play local tracks with Play/Pause, Previous/Next, seeking, and volume.
- [x] Show track details and scan errors from the track context menu.
- [x] Use the folder picker's explicit Confirm action when registering a folder.
- [x] Add embedded cover-art reading and thumbnails where supported.
- [x] Add metadata editing with explicit Save/Cancel and bulk-edit support.
- [x] Add Local Music views for All Tracks, Artists, Albums, and Folders.
- [x] Implement accepted track actions and safe playlist/Favorites membership operations.

### 3. Integrated search and source sessions
- [x] Implement the shared normalized search result model and source adapter contract.
- [x] Implement YouTube search and URL handoff.
- [x] Implement Spotify metadata lookup and matching-source resolution through spotDL; Spotify protected audio streams are not extracted.
- [x] Implement SoundCloud search and URL handoff.
- [x] Add the unified Home search interface, Local Music search, source filters, result details, source status rows, and recent-search history.
- [x] Add persistent source enable/disable settings and Spotify application-credential storage through the operating-system credential store.
- [ ] Validate provider authentication/session handling where required; never store user passwords in plaintext.
- [ ] Validate Spotify matching and the accepted manual Find Alternative workflow against real provider results.
- [ ] Verify provider-specific reliability, rate limits, source restrictions, and URL handoff on Windows.

### 4. Downloads
- [x] Integrate yt-dlp and FFmpeg post-processing for supported source URLs and output formats.
- [x] Implement the persistent unified Download Queue and progress reporting.
- [x] Implement background queue processing, pause/resume, retry, cancellation, and restart recovery.
- [x] Apply destination, format, default quality setting, duplicate protection, and Artist/Album/Track organization.
- [ ] Validate real downloads and FFmpeg conversions from each supported source on the owner's Windows computer.
- [ ] Confirm the available quality/bitrate levels and source-specific limitations.

### 5. Library, collections, and player
- [x] Implement playlists and Favorites with persistent storage and safe-removal rules.
- [x] Implement collection creation, rename/delete, track assignment, and accepted context actions.
- [x] Add persistent drag-and-drop ordering for playlists, Favorites, and Favorites collections.
- [x] Implement the compact and expanded player, playback queue, and saved playback state.
- [x] Add synchronized lyrics with plain-lyrics fallback, language selection, and manual follow/scroll control.
- [ ] Complete and verify any remaining accepted Settings, notification, keyboard-shortcut, and responsive-layout requirements.
- [ ] Smoke-test all library and player workflows on Windows, including Qt multimedia playback and restored playback state.

### 6. Branding and visual system
- [x] Add the agreed branding and UI asset directory structure.
- [x] Integrate the main SVG logo and Windows application icon.
- [x] Record Lucide Icons as the standard icon family.
- [x] Integrate Lucide icons into navigation, compact/expanded player controls, and remaining interface action buttons.
- [ ] Complete visual review and responsive checks against the accepted GUI specification.

### 7. First Windows test release
- [x] Implement repeatable Windows x64 packaging with PyInstaller (PR #35).
- [x] Build the Windows test ZIP in GitHub Actions and verify the executable and bundled branding assets (PR #35).
- [ ] Run the test build on the owner's Windows computer and write the final run/install instructions.
- [ ] Test the complete first-version workflow on the owner's Windows computer.
- [ ] Fix issues found during the end-to-end test cycle.
- [ ] Update project status and mark V1 release readiness only after the test build is validated.

## Completed GUI correction milestone — PR #41

- [x] Keep Home in navigation as an empty/inactive placeholder until its future role is defined.
- [x] Move Download Queue into Download; remove the separate Download Queue navigation item.
- [x] Keep Home as a placeholder and place online Search, Results, and Download Queue together in Download; add a draggable horizontal splitter with more default space allocated to Search.
- [x] Move Local Music folder management into a separate dialog launched by a compact **Manage Music Folders** button; maximize track-list space.
- [x] Reorder search result columns to Artist, Track, compact Duration, and a per-row Download action.
- [x] Display Artist and Track distinctly in compact and expanded player views.
- [x] Review `senna_music/core` for future Video compatibility. No broad refactor is needed now; keep current Music modules and user-data paths stable, and add Video-specific modules only when that work begins.

**Verification:** PR #41 CI passed (pytest + Ruff), and the Windows Test Build passed through ZIP artifact upload.

## Later milestones

- Video Library tab, video downloads within the Download area, and a dedicated Video Player screen (scope to be defined later; not part of current Music implementation).
- Public branding migration to **Senna Media Player** while retaining `Senna_Music` repository and `senna_music` internal package unless a technical reason requires otherwise.
- CLI using the same Core.
- Torrent adapter for lawful content.
- AI-agent integration.
- Backup/recovery and automatic updates.
- Advanced lyrics translation and optional visual polish.

## Definition of done

A task is complete when its acceptance criteria are met, relevant tests pass, documentation reflects the implementation, and the PR records the verification evidence. A feature that passes automated CI may still require a Windows desktop smoke test before it is considered validated.


## Download workspace corrections — PR #43

- [x] Remove Recent Searches and Filter from Download.
- [x] Place Search Results directly below search controls without a splitter.
- [x] Restore Source and keep Album out of Search Results.
- [x] Move the draggable splitter between Search Results and Download Queue.
- [x] Size the Download column to its button text and label each action **Download**.
- [x] Use a default Downloads/Senna Music destination and allow changing it in Settings.
