from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QByteArray, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer


def _asset_root() -> Path:
    """Return the asset directory for source runs and frozen Windows builds."""
    bundle_directory = getattr(sys, "_MEIPASS", None)
    if getattr(sys, "frozen", False) and bundle_directory:
        return Path(bundle_directory) / "assets"
    return Path(__file__).resolve().parents[2] / "assets"


def asset_path(*parts: str) -> Path:
    """Return a path to a repository-level or bundled application asset."""
    return _asset_root().joinpath(*parts)


def lucide_icon(name: str, color: str = "#c4c8d0", *, filled: bool = False) -> QIcon:
    """Render a bundled Lucide SVG as a colorized Qt icon."""
    path = asset_path("ui", "navigation", f"{name}.svg")
    if not path.is_file():
        path = asset_path("ui", "player", f"{name}.svg")
    if not path.is_file():
        path = asset_path("ui", "controls", f"{name}.svg")
    if not path.is_file():
        return QIcon()

    svg = path.read_text(encoding="utf-8").replace("currentColor", color)
    if filled:
        svg = svg.replace('fill="none"', f'fill="{color}"', 1)

    renderer = QSvgRenderer(QByteArray(svg.encode("utf-8")))
    if not renderer.isValid():
        return QIcon()

    pixmap = QPixmap(48, 48)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    renderer.render(painter)
    painter.end()
    return QIcon(pixmap)
