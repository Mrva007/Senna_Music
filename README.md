# Senna Music

Senna Music is a **local-first Windows desktop music application** for managing and playing a personal music library, searching supported online music sources, and downloading audio when the source permits it.

The application is music-only. Video playback is out of scope.

## Current build

**Version:** 0.1.0 — V1 feature integration and repeatable Windows test packaging are implemented; owner-side end-to-end validation remains.

### Local music library
- Recursively scan and index MP3, M4A, FLAC, WAV, and OGG files.
- Monitor registered folders and rescan in the background.
- Read and edit supported audio metadata, including bulk editing.
- Display embedded cover artwork where available.
- Browse All Tracks, Artists, Albums, and Folders.
- Play local music with seeking, volume, and persistent playback state.
- Organize tracks with playlists and Favorites collections, including saved drag-and-drop ordering.

### Integrated search
- Search Local Music, YouTube, Spotify metadata, and SoundCloud from Home.
- Use source-specific adapters and a unified results interface.
- Enable or disable online sources and filter results by source.
- View result details, source links, and recent search history.
- Spotify track metadata can be matched to audio on another supported source. Senna Music does **not** extract Spotify's protected audio stream.

### Downloads
- Use yt-dlp for supported source URLs and FFmpeg for supported post-processing/conversion.
- Manage downloads in a persistent queue with progress, pause/resume, retry, cancellation, and restart recovery.
- Configure destination, output format, and default quality.
- Organize downloaded files by Artist/Album/Track and avoid overwriting existing files.
- Downloads are limited to content the source officially permits.

### Player and lyrics
- Use the compact player or open the expanded player.
- Manage the playback queue, Shuffle, and Repeat.
- Restore the last track, playback position, and queue on next launch.
- Fetch synchronized lyrics when available, with plain-lyrics fallback and language selection.

### Branding, interface, and Windows test packaging
- Bundled application branding and Windows application icon.
- Lucide Icons used consistently across navigation, player, and interface controls.
- Repeatable Windows x64 one-folder packaging using PyInstaller.
- GitHub Actions validates tests/lint, builds the executable, verifies bundled branding assets, and uploads a ZIP test artifact.

The generated ZIP is a CI test artifact, not a signed installer or a validated end-user release. FFmpeg remains an external dependency.

## Validation still required

The application is under active V1 development and is not yet a release build. The following still require work:
- Validate provider sessions/authentication, source restrictions, and search reliability on Windows.
- Test real downloads and FFmpeg conversions from each supported source.
- Smoke-test local playback, queue recovery, lyrics synchronization, and complete GUI workflows on Windows.
- Finish remaining accepted Settings, notification, keyboard-shortcut, and responsive-layout checks.
- Run the packaged application on the owner's Windows computer and complete end-to-end smoke testing.

## Technology baseline

- Python 3.11+
- PySide6 / Qt for the Windows desktop GUI and multimedia playback
- SQLite for local application data
- Mutagen for local audio metadata and embedded artwork
- yt-dlp and spotDL for supported search/download resolution workflows
- FFmpeg for supported audio post-processing and conversion
- keyring for operating-system credential storage

## Run from source (Windows)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
python -m senna_music
```

FFmpeg must be available to the download workflow for conversions that require it. Configure its location in Settings when it is not discoverable automatically.

## Project documentation

- [Product specification](docs/PRODUCT_SPECIFICATION.md)
- [GUI specification](docs/GUI_SPECIFICATION.md)
- [Decision log](docs/DECISIONS.md)
- [Open questions](docs/OPEN_QUESTIONS.md)
- [Project status](docs/PROJECT_STATUS.md)
- [Roadmap](docs/ROADMAP.md)
- [Development workflow](docs/DEVELOPMENT_WORKFLOW.md)

GitHub is the source of truth. Implementation is delivered in small, reviewable pull requests, with tests and documentation updated alongside each milestone.
