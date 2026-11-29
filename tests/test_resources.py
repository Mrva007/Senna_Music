from senna_music.resources import asset_path


def test_branding_assets_are_available():
    assert asset_path("branding", "logo", "glavni_logo.svg").is_file()
    assert asset_path("branding", "icons", "windows_app_icon.ico").is_file()


def test_lucide_navigation_and_player_icons_are_available():
    icons = (
        "house", "library", "list-music", "heart", "download", "plug", "settings",
        "skip-back", "play", "pause", "skip-forward", "maximize", "volume-2",
    )
    for icon in icons:
        assert asset_path("ui", "icons", f"{icon}.svg").is_file()
