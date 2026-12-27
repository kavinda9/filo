"""Load FILO's icons from the PNG files in assets/icons/."""
from functools import lru_cache

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPixmap

from filo.resources import asset_path


@lru_cache(maxsize=None)
def _load(folder: str, name: str) -> QPixmap:
    # A missing file gives an empty picture instead of crashing the app.
    return QPixmap(str(asset_path("icons", folder, f"{name}.png")))


def icon(name: str) -> QIcon:
    """A sidebar icon, e.g. icon("Home") loads icons/sidebar/home.png."""
    return QIcon(_load("sidebar", name.lower()))


def art_pixmap(name: str, size: int, ratio: float = 1.0) -> QPixmap:
    """A card icon, `size` device-independent pixels wide, sharp on any screen."""
    source = _load("cards", name)
    if source.isNull():
        return source
    pixmap = source.scaled(round(size * ratio), round(size * ratio),
                           Qt.KeepAspectRatio, Qt.SmoothTransformation)
    pixmap.setDevicePixelRatio(ratio)
    return pixmap