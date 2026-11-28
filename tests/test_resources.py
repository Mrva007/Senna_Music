from senna_music.resources import asset_path


def test_branding_assets_are_available():
    assert asset_path("branding", "logo", "glavni_logo.svg").is_file()
    assert asset_path("branding", "icons", "windows_app_icon.ico").is_file()
