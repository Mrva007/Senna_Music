import senna_music.resources as resources
from senna_music.resources import asset_path


def test_branding_assets_are_available():
    assert asset_path("branding", "logo", "glavni_logo.svg").is_file()
    assert asset_path("branding", "icons", "windows_app_icon.ico").is_file()


def test_lucide_navigation_icons_are_available():
    icons = ("house", "library", "list-music", "heart", "download", "plug", "settings")
    for icon in icons:
        assert asset_path("ui", "navigation", f"{icon}.svg").is_file()


def test_lucide_player_icons_are_available():
    icons = ("skip-back", "play", "pause", "skip-forward", "maximize", "volume-2")
    for icon in icons:
        assert asset_path("ui", "player", f"{icon}.svg").is_file()


def test_lucide_control_icons_are_available():
    icons = (
        "search", "trash-2", "folder-plus", "refresh-cw", "filter-x", "folder-minus",
        "play", "pause", "x-circle", "rotate-ccw", "save", "list-plus", "pencil",
        "plus", "heart-plus", "heart-minus", "folder-open", "scroll-text", "shuffle",
    )
    for icon in icons:
        assert asset_path("ui", "controls", f"{icon}.svg").is_file()


def test_asset_path_uses_pyinstaller_bundle_directory_when_frozen(tmp_path, monkeypatch):
    monkeypatch.setattr(resources.sys, "frozen", True, raising=False)
    monkeypatch.setattr(resources.sys, "_MEIPASS", str(tmp_path), raising=False)

    assert resources.asset_path("branding", "logo", "glavni_logo.svg") == (
        tmp_path / "assets" / "branding" / "logo" / "glavni_logo.svg"
    )
