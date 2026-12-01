"""Find bundled files, both from source and inside a packaged app."""
import sys
from pathlib import Path


def asset_path(*parts: str) -> Path:
    # PyInstaller unpacks bundled files into sys._MEIPASS.
    root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))
    return root.joinpath("assets", *parts)