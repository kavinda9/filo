"""The welcome area at the top of the home screen."""
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor, QFont, QFontMetrics, QLinearGradient, QPainter, QPainterPath,
    QPixmap,
)
from PySide6.QtWidgets import QWidget

from filo.resources import asset_path

HEIGHT = 230
LEFT = 40
ART_WIDTH = 430

DARK = QColor("#14123f")
PURPLE = QColor("#5a1fe8")
PAGE = QColor("#f6f5ff")


class HomeHeader(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setFixedHeight(HEIGHT)
        self.setAccessibleName("Welcome to FILO")
        self._art = QPixmap(str(asset_path("header_art.png")))

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHints(
            QPainter.Antialiasing | QPainter.SmoothPixmapTransform
            | QPainter.TextAntialiasing)
        self._draw_waves(painter)
        self._draw_art(painter)
        self._draw_text(painter)

    def _draw_waves(self, painter: QPainter) -> None:
        w, h = self.width(), self.height()

        # Two soft shapes that get stronger towards the right.
        for top, alpha in ((0.05, 70), (0.45, 55)):
            wave = QPainterPath(QPointF(w * 0.30, h))
            wave.cubicTo(w * 0.52, h * 0.85, w * 0.55, h * top,
                         w * 0.76, h * (top + 0.20))
            wave.cubicTo(w * 0.88, h * (top + 0.32), w * 0.94, h * top,
                         w, h * top)
            wave.lineTo(w, h)
            wave.closeSubpath()

            fade = QLinearGradient(w * 0.30, h, w, 0)
            fade.setColorAt(0, QColor(150, 140, 255, 0))
            fade.setColorAt(1, QColor(120, 130, 255, alpha))
            painter.fillPath(wave, fade)

        # Melt the bottom edge into the page colour.
        bottom = QLinearGradient(0, h * 0.62, 0, h)
        bottom.setColorAt(0, QColor(PAGE.red(), PAGE.green(), PAGE.blue(), 0))
        bottom.setColorAt(1, PAGE)
        painter.fillRect(QRectF(0, h * 0.62, w, h * 0.38 + 1), bottom)

    def _draw_art(self, painter: QPainter) -> None:
        if self._art.isNull():  # artwork missing: just show the waves
            return
        width = min(ART_WIDTH, self.width() * 0.45)
        height = width * self._art.height() / self._art.width()
        target = QRectF(self.width() - width, (self.height() - height) / 2,
                        width, height)
        painter.drawPixmap(target, self._art, QRectF(self._art.rect()))

    def _draw_text(self, painter: QPainter) -> None:
        title = QFont(self.font())
        title.setPixelSize(40)
        title.setBold(True)
        painter.setFont(title)

        # The title is drawn in parts so that "FILO" can be purple.
        x = LEFT
        for text, colour in (("Welcome to ", DARK), ("FILO", PURPLE),
                             ("!", DARK)):
            painter.setPen(colour)
            painter.drawText(QPointF(x, 105), text)
            x += QFontMetrics(title).horizontalAdvance(text)

        subtitle = QFont(self.font())
        subtitle.setPixelSize(19)
        painter.setFont(subtitle)
        painter.setPen(DARK)
        painter.drawText(
            QRectF(LEFT, 125, self.width() - LEFT, 32),
            Qt.AlignLeft | Qt.AlignVCenter,
            "Smarter file organization, right at your fingertips.")