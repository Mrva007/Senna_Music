# Senna Music — Project Status

**Current milestone:** V1 feature integration and repeatable Windows test packaging complete; owner-side end-to-end validation  
**Current version:** 0.1.0 (early development)  
**Implementation:** Authorized by the owner on 2026-11-27  
**Repository:** https://github.com/Mrva007/Senna_Music

## Current GitHub state

- PRs #15–#39 are merged into `main` (including PR #38 online-search entry-point fix and PR #39 Windows Taskbar application identity fix).
- Latest code fixes: PR #38 and PR #39. The latest repository update after those fixes is the owner-uploaded `USER_TESTING_002.md` evidence.
- PR #35 CI passed: all 38 pytest tests and Ruff checks passed.
- PR #35 Windows Test Build passed: packaging completed, executable and branding assets were verified, and the ZIP artifact was uploaded.
- The generated `SennaMusic-Windows-x64` artifact is available in GitHub Actions for 14 days (until 2026-12-13). It is a test artifact, not a signed installer.
- FFmpeg remains an external dependency; it is not bundled.
- GitHub `main` is the source of truth. No unmerged implementation is considered complete.

## Implemented foundation and features

- Music-first, local-first Windows desktop application built with PySide6; Video is planned as a later expansion of the same application.
- Left navigation, central workspace, Home search, separate Local Music page, and bottom compact player.
- SQLite persistence for settings, registered music folders, library tracks, playlists, Favorites, playback queue, and downloads.
- Recursive local library scanning, background rescanning, metadata reading/editing, embedded artwork, and damaged-file reporting.
- Local playback, seeking, volume, compact and expanded player, persistent playback queue and playback state.
- Local Music views for All Tracks, Artists, Albums, and Folders.
- Playlists and Favorites, including collections, safe membership handling, and persistent drag-and-drop ordering.
- Integrated YouTube, Spotify metadata/matching, SoundCloud, and Local Music search with source-specific adapters and a unified results interface.
- Persistent download queue, background worker, progress, pause/resume, retry/cancel, restart recovery, format conversion hooks, and destination organization.
- Synchronized and plain lyrics lookup with provider fallback and language selection.
- Branding assets integrated into the application, including the main SVG logo and Windows application icon.
- Lucide Icons established and integrated across navigation, player, and interface controls.
- Windows GitHub Actions CI runs pytest and Ruff for pull requests and pushes to `main`.
- A separate Windows Test Build workflow packages the application as a PyInstaller one-folder distribution, verifies the executable and bundled branding assets, and uploads a ZIP artifact.

## Next owner-confirmed GUI work

1. Keep Home in navigation; it may remain empty/inactive until its future purpose is defined.
2. Move Download Queue inside Download and remove it as a separate navigation destination.
3. Keep Home as a placeholder; place online Search, Results, and Download Queue together in Download, with a draggable horizontal splitter and more default space for Search.
4. Move Local Music folder management into a separate dialog opened by a compact **Manage Music Folders** button; maximize track-list space.
5. Correct search results to Artist, Track, compact Duration, and a Download action at the end of each result; display Artist and Track distinctly in both player views.
6. After these GUI corrections, review the existing `senna_music/core` structure before the Music feature set is complete, making only necessary preparations for future Video.

## Current milestone: validation and release readiness

The main V1 feature areas have been implemented, but this does not yet mean the application is release-ready. The remaining work is primarily validation, provider-specific reliability, and packaging:

1. Verify real YouTube, Spotify, and SoundCloud search/download flows on the owner's Windows computer, including source restrictions and matching behaviour.
2. Validate authenticated-session handling for providers that require it. Never store account passwords in plaintext.
3. Test actual downloads, FFmpeg conversions, queue recovery, and duplicate handling end to end.
4. Smoke-test local playback, metadata editing, playlists, Favorites, drag-and-drop, lyrics synchronization, and GUI behaviour on Windows.
5. Finish any remaining accepted Settings, notification, keyboard-shortcut, and responsive-layout requirements.
6. Run the generated Windows test build on the owner's computer, verify startup and core workflows, and prepare clear run/install instructions.

## Verification status

- Automated CI is configured to run pytest and Ruff on Windows.
- PR #35's final head passed both CI and the Windows Test Build workflow.
- The Windows workflow created and uploaded the ZIP artifact; this confirms packaging in GitHub Actions, not runtime behaviour on the owner's specific computer.
- Automated tests do not replace desktop smoke testing. Qt multimedia playback, provider authentication, real downloads, FFmpeg conversion, and the complete user workflow still require validation on the owner's Windows computer.
- The application remains an early development build until the generated package has been run and the V1 workflows have been tested on the owner's Windows computer.

## Deferred beyond V1

Torrent search, CLI/agent integration, backup/recovery, automatic updates, advanced lyrics translation, and optional visual polish beyond the accepted GUI specification.
