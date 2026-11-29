from __future__ import annotations

from pathlib import Path

_ASSET_ROOT = Path(__file__).resolve().parents[2] / "assets"


def asset_path(*parts: str) -> Path:
    """Return a path to a repository-level application asset."""
    return _ASSET_ROOT.joinpath(*parts)
