"""The loading screen shown while FILO starts."""
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor, QFont, QFontDatabase, QGuiApplication, QLinearGradient,
    QPainter, QPainterPath, QPixmap,
)
from PySide6.QtWidgets import QWidget

from filo.resources import asset_path

TAGLINE = "Your files. Better organized."

# All positions use the coordinates of the original 1076 x 603 design.
DESIGN_W, DESIGN_H = 1076, 603
LOGO_RECT = QRectF(190, 59, 626, 389)
BAR_RECT = QRectF(325, 497, 445, 46)
BAR_RADIUS = 18
TEXT_PIXEL_SIZE = 29
WINDOW_W = 960

# (position, colour) pairs sampled from the design, top to bottom.
BACKGROUND = [
    (0.00, "#b7f2ff"), (0.10, "#9fd2f1"), (0.20, "#8db3e2"),
    (0.30, "#7b94d4"), (0.40, "#6875c6"), (0.50, "#5657b8"),
    (0.60, "#46489e"), (0.70, "#363b83"), (0.80, "#262d68"),
    (0.90, "#15204d"), (1.00, "#051131"),
]
YELLOW = QColor("#ffe16e")
EMPTY_BAR = QColor(255, 255, 255, 38)


class SplashScreen(QWidget):
    def __init__(self) -> None:
        super().__init__(None, Qt.SplashScreen | Qt.FramelessWindowHint)
        self.setWindowTitle("FILO")
        self.setAccessibleName("FILO is loading")
        self._progress = 0.0
        self._logo = QPixmap(str(asset_path("image1.png")))
        if self._logo.isNull():
            raise FileNotFoundError(asset_path("image1.png"))
        self._font = self._load_font()
        self.setFixedSize(WINDOW_W, round(WINDOW_W * DESIGN_H / DESIGN_W))
        self._center()

    @property
    def progress(self) -> float:
        return self._progress

    def set_progress(self, value: float) -> None:
        """Set how full the yellow bar is, from 0.0 to 1.0."""
        self._progress = max(0.0, min(1.0, value))
        self.update()

    def _load_font(self) -> QFont:
        font_id = QFontDatabase.addApplicationFont(
            str(asset_path("fonts", "LilitaOne-Regular.ttf")))
        families = QFontDatabase.applicationFontFamilies(font_id)
        font = QFont(families[0]) if families else QFont()
        font.setPixelSize(TEXT_PIXEL_SIZE)
        return font

    def _center(self) -> None:
        screen = QGuiApplication.primaryScreen()
        if screen:
            area = screen.availableGeometry()
            self.move(area.center() - self.rect().center())

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHints(
            QPainter.Antialiasing | QPainter.SmoothPixmapTransform
            | QPainter.TextAntialiasing)
        painter.scale(self.width() / DESIGN_W, self.height() / DESIGN_H)

        gradient = QLinearGradient(QPointF(0, 0), QPointF(0, DESIGN_H))
        for position, colour in BACKGROUND:
            gradient.setColorAt(position, QColor(colour))
        painter.fillRect(QRectF(0, 0, DESIGN_W, DESIGN_H), gradient)

        painter.drawPixmap(LOGO_RECT, self._logo, QRectF(self._logo.rect()))
        self._draw_bar(painter)

    def _draw_bar(self, painter: QPainter) -> None:
        shape = QPainterPath()
        shape.addRoundedRect(BAR_RECT, BAR_RADIUS, BAR_RADIUS)
        painter.setFont(self._font)

        # Empty bar: faint track with white text.
        painter.fillPath(shape, EMPTY_BAR)
        painter.setPen(QColor("white"))
        painter.drawText(BAR_RECT, Qt.AlignCenter, TAGLINE)

        # Filled part: the same bar in yellow with black text, clipped
        # to the current progress.
        painter.save()
        painter.setClipRect(QRectF(
            BAR_RECT.left(), BAR_RECT.top(),
            BAR_RECT.width() * self._progress, BAR_RECT.height()))
        painter.fillPath(shape, YELLOW)
        painter.setPen(QColor("black"))
        painter.drawText(BAR_RECT, Qt.AlignCenter, TAGLINE)
        painter.restore()