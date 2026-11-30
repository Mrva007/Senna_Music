# Senna Music — Project Status

**Current milestone:** V1 feature integration and repeatable Windows test packaging complete; owner-side end-to-end validation  
**Current version:** 0.1.0 (early development)  
**Implementation:** Authorized by the owner on 2026-11-27  
**Repository:** https://github.com/Mrva007/Senna_Music

## Current GitHub state

- PRs #15–#41 are merged into `main` (PR #40 records the Senna Media Player direction; PR #41 implements the latest GUI corrections).
- Latest code change: PR #41 — Download workspace, Home placeholder, Local Music folder dialog, search-result layout, and separated player metadata.
- PR #41 CI passed: pytest and Ruff checks completed successfully.
- PR #41 Windows Test Build passed: PyInstaller packaging, executable/branding verification, ZIP creation, and artifact upload all completed successfully.
- The `SennaMusic-Windows-x64` test artifact from PR #41 is available in GitHub Actions until 2026-12-14. It is not a signed installer or a validated end-user release.
- FFmpeg remains an external dependency; it is not bundled.
- GitHub `main` is the source of truth. No unmerged implementation is considered complete.

## Implemented foundation and features

- Music-first, local-first Windows desktop application built with PySide6; Video is planned as a later expansion of the same application.
- Left navigation, central workspace, reserved Home page, combined Download search/results/queue workspace, separate Local Music page, and bottom compact player.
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

## Architecture review — completed 2026-11-30

- Existing package: `src/senna_music/`, with `core/` as a service namespace.
- Shared foundation: `core/storage.py` owns SQLite connection, settings, library/collection tables, and the persistent download queue.
- Current audio-specific services inside `core/`: `scanner.py`, `metadata.py`, `lyrics.py`, and `downloads.py`; `collections.py` and `search.py` are also currently shaped around music tracks and results.
- There is no separate `music/` or `video/` package yet, and no Video implementation. The current `core` is a useful service foundation, not a finished media-agnostic engine.
- **Recommendation:** do not reorganize the working Music code now. Keep the existing Python package, database filename, and user-data directory stable. When Video implementation begins, add a separate Video domain module and extend shared queue/storage structures only where concrete Video requirements need it. Keep current Music behaviour and data intact.

## Next owner-confirmed work

1. Owner-side Windows smoke testing of the PR #41 test build and current Music workflows.
2. Continue remaining V1 validation: provider sessions/search reliability, permitted downloads and FFmpeg conversions, queue recovery, playback, lyrics, and GUI workflows.
3. Keep the planned Video expansion deferred until the Music milestone is sufficiently validated.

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
