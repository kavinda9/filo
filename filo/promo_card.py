"""The purple banner with the rocket."""
from PySide6.QtCore import QRectF, Qt, Signal
from PySide6.QtGui import QColor, QLinearGradient, QPainter, QPainterPath, QPixmap
from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QVBoxLayout

from filo.resources import asset_path

ART_SPACE = 180  # room kept free on the left for the rocket


class PromoCard(QFrame):
    page_requested = Signal(str)

    def __init__(self) -> None:
        super().__init__()
        self.setMinimumSize(420, 210)
        self.setAccessibleName("Keep your files organized")
        self._art = QPixmap(str(asset_path("rocket_art.png")))

        layout = QVBoxLayout(self)
        layout.setContentsMargins(ART_SPACE, 20, 20, 20)
        layout.setSpacing(6)

        title = QLabel("Keep your files\norganized and efficient!")
        title.setObjectName("promoTitle")
        subtitle = QLabel("Let FILO do the hard work for you.")
        subtitle.setObjectName("promoText")
        subtitle.setWordWrap(True)
        button = QPushButton("Learn More  →")
        button.setObjectName("outlineButton")
        button.setCursor(Qt.PointingHandCursor)
        button.clicked.connect(lambda: self.page_requested.emit("About"))

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(10)
        layout.addWidget(button, 0, Qt.AlignLeft)
        layout.addStretch()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
        shape = QPainterPath()
        shape.addRoundedRect(QRectF(self.rect()), 22, 22)

        fill = QLinearGradient(0, 0, self.width(), self.height())
        fill.setColorAt(0, QColor("#2c2a8c"))
        fill.setColorAt(1, QColor("#5b36c9"))
        painter.fillPath(shape, fill)

        if not self._art.isNull():
            painter.setClipPath(shape)
            height = self.height()
            width = height * self._art.width() / self._art.height()
            painter.drawPixmap(QRectF(0, 0, width, height), self._art,
                               QRectF(self._art.rect()))