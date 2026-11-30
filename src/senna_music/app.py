from __future__ import annotations

import ctypes
import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from senna_music.core.storage import initialize_database
from senna_music.resources import asset_path
from senna_music.ui.main_window import MainWindow


def main() -> int:
    initialize_database()
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Admir.SennaMusic")
    app = QApplication(sys.argv)
    app.setApplicationName("Senna Music")
    app.setOrganizationName("Admir")
    app.setApplicationVersion("0.1.0")
    app.setWindowIcon(QIcon(str(asset_path("branding", "icons", "windows_app_icon.ico"))))
    window = MainWindow()
    window.show()
    return app.exec()
