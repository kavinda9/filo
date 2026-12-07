"""Coloured icons for the home screen cards, drawn from SVG text."""
from PySide6.QtCore import QByteArray, Qt
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer

SHAPES = {
    "scan": (
        '<path fill="#eef0ff" d="M3 6a2 2 0 0 1 2-2h5l2 3h7a2 2 0 0 1 2 2v9'
        'a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'
        '<circle cx="15" cy="15" r="4.5" fill="#5a4fe0" stroke="#eef0ff" '
        'stroke-width="1.8"/>'
        '<path d="M18.5 18.5 22 22" stroke="#eef0ff" stroke-width="2.4" '
        'stroke-linecap="round"/>'),
    "duplicates": (
        '<rect x="8" y="3" width="13" height="15" rx="2.5" fill="#8a7dff"/>'
        '<rect x="3" y="7" width="13" height="15" rx="2.5" fill="#5b4be8"/>'
        '<path d="M6.5 12h6M6.5 15.5h6" stroke="white" stroke-width="1.6" '
        'stroke-linecap="round"/>'),
    "organize": (
        '<path fill="#ffc94d" d="M2 6a2 2 0 0 1 2-2h5.5l2 2.5H20a2 2 0 0 1 2 '
        '2V18a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2z"/>'
        '<path fill="#ffe08a" d="M2 11a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v7a2 2 0 '
        '0 1-2 2H4a2 2 0 0 1-2-2z"/>'),
    "relationships": (
        '<path d="M12 6 5.5 18M12 6l6.5 12M5.5 18h13" stroke="#6a5af0" '
        'stroke-width="2" fill="none"/>'
        '<circle cx="12" cy="6" r="3.4" fill="#6a5af0"/>'
        '<circle cx="5.5" cy="18" r="3.4" fill="#4aa3ff"/>'
        '<circle cx="18.5" cy="18" r="3.4" fill="#8a5cf0"/>'),
    "suggestions": (
        '<path fill="#ffc94d" d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 '
        '12 2z"/><rect x="8.5" y="18" width="7" height="2.4" rx="1.2" '
        'fill="#e8a020"/><rect x="10" y="21" width="4" height="1.8" rx=".9" '
        'fill="#e8a020"/>'),
    "arrow": (
        '<circle cx="12" cy="12" r="10.5" fill="none" stroke="#6a5af0" '
        'stroke-width="1.6"/><path d="M7.5 12h9M13 8l4 4-4 4" fill="none" '
        'stroke="#6a5af0" stroke-width="1.8" stroke-linecap="round" '
        'stroke-linejoin="round"/>'),
    "bolt": '<path fill="#ffc94d" d="M13 2 4 14h6l-1 8 9-12h-6z"/>',
}


def art_pixmap(name: str, size: int, ratio: float = 1.0) -> QPixmap:
    """Return a sharp pixmap of an icon, `size` device-independent pixels."""
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
           f'{SHAPES[name]}</svg>')
    pixmap = QPixmap(round(size * ratio), round(size * ratio))
    pixmap.fill(Qt.transparent)
    painter = QPainter(pixmap)
    QSvgRenderer(QByteArray(svg.encode())).render(painter)
    painter.end()
    pixmap.setDevicePixelRatio(ratio)
    return pixmap