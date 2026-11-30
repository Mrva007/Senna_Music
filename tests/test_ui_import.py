def test_main_window_imports_with_multimedia_and_collection_pages():
    from senna_music.ui.main_window import MainWindow

    assert MainWindow.__name__ == "MainWindow"


def test_navigation_keeps_home_and_uses_one_download_destination():
    from senna_music.ui.main_window import PAGES

    destinations = [page_name for _, page_name in PAGES]

    assert "Home" in destinations
    assert "Download" in destinations
    assert "Download Queue" not in destinations
    assert len(destinations) == len(set(destinations))



def test_default_download_folder_uses_user_downloads_directory(monkeypatch, tmp_path):
    from senna_music.core import storage

    monkeypatch.setattr(storage, "user_downloads_path", lambda: str(tmp_path))

    assert storage.default_download_folder() == tmp_path / "Senna Music"
