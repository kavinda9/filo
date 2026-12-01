"""Small white icons for the sidebar, drawn from SVG text."""
from PySide6.QtCore import QByteArray, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer

SHAPES = {
    "Home": '<path fill="white" d="M3 11 12 3l9 8v10h-6v-6H9v6H3z"/>',
    "Scan": '<g fill="none" stroke="white" stroke-width="2.4" '
            'stroke-linecap="round"><circle cx="10" cy="10" r="6.5"/>'
            '<path d="M15 15l6 6"/></g>',
    "Organize": '<path fill="white" d="M3 5h7l2 3h9v11H3z"/>',
    "Graph": '<g stroke="white" stroke-width="2" fill="white">'
             '<path d="M12 6 5 17h14z" fill="none"/>'
             '<circle cx="12" cy="6" r="3"/><circle cx="5" cy="17" r="3"/>'
             '<circle cx="19" cy="17" r="3"/></g>',
    "Settings": '<g fill="none" stroke="white">'
                '<circle cx="12" cy="12" r="6" stroke-width="4"/>'
                '<circle cx="12" cy="12" r="9" stroke-width="3" '
                'stroke-dasharray="3.5 3.57"/></g>',
    "About": '<g fill="none" stroke="white" stroke-width="2" '
             'stroke-linecap="round"><circle cx="12" cy="12" r="9"/>'
             '<path d="M12 11v6M12 7.5v.1"/></g>',
}


def icon(name: str) -> QIcon:
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
           f'{SHAPES[name]}</svg>')
    pixmap = QPixmap(96, 96)  # large, so it stays sharp when scaled
    pixmap.fill(Qt.transparent)
    painter = QPainter(pixmap)
    QSvgRenderer(QByteArray(svg.encode())).render(painter)
    painter.end()
    return QIcon(pixmap)