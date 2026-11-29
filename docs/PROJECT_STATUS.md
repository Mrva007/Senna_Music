# Senna Music — Project Status

**Current milestone:** V1 feature integration complete; Windows end-to-end validation and test release  
**Current version:** 0.1.0 (early development)  
**Implementation:** Authorized by the owner on 2026-11-27  
**Repository:** https://github.com/Mrva007/Senna_Music

## Current GitHub state

- PRs #15–#32 are merged into `main`.
- Latest completed change: PR #32, integrating Lucide icons into the remaining interface controls.
- PR #32 Windows GitHub Actions CI completed successfully; pytest and Ruff passed.
- No pull requests were open when this status was reviewed on 2026-11-29.
- GitHub `main` is the source of truth. No unmerged implementation is considered complete.

## Implemented foundation and features

- Standalone, music-only, local-first Windows desktop application built with PySide6.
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

## Current milestone: validation and release readiness

The main V1 feature areas have been implemented, but this does not yet mean the application is release-ready. The remaining work is primarily validation, provider-specific reliability, and packaging:

1. Verify real YouTube, Spotify, and SoundCloud search/download flows on the owner's Windows computer, including source restrictions and matching behaviour.
2. Validate authenticated-session handling for providers that require it. Never store account passwords in plaintext.
3. Test actual downloads, FFmpeg conversions, queue recovery, and duplicate handling end to end.
4. Smoke-test local playback, metadata editing, playlists, Favorites, drag-and-drop, lyrics synchronization, and GUI behaviour on Windows.
5. Finish any remaining accepted Settings, notification, keyboard-shortcut, and responsive-layout requirements.
6. Select and implement repeatable Windows packaging, then produce a test build with run/install instructions.

## Verification status

- Automated CI is configured to run pytest and Ruff on Windows.
- PR #32's final head passed the GitHub Actions CI workflow.
- Automated tests do not replace desktop smoke testing. Qt multimedia playback, provider authentication, real downloads, FFmpeg conversion, and the complete user workflow still require validation on the owner's Windows computer.
- The application remains an early development build until the V1 test release has been built and tested.

## Deferred beyond V1

Torrent search, CLI/agent integration, backup/recovery, automatic updates, advanced lyrics translation, and optional visual polish beyond the accepted GUI specification.
