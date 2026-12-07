"""The purple card with the Start Scan button and the Quick Actions."""
from PySide6.QtCore import QPointF, QRectF, Qt, Signal
from PySide6.QtGui import (
    QColor, QFont, QLinearGradient, QPainter, QPainterPath, QRadialGradient,
)
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QPushButton, QVBoxLayout,
    QWidget,
)

from filo.art_icons import art_pixmap

# (label, icon, page opened when clicked)
ACTIONS = [
    ("Find Duplicates", "duplicates", "Scan"),
    ("Organize Files", "organize", "Organize"),
    ("View Relationships", "relationships", "Graph"),
    ("View Suggestions", "suggestions", "Organize"),
]


class ScanButton(QPushButton):
    """The big round Start Scan button."""

    def __init__(self) -> None:
        super().__init__()
        self.setFixedSize(210, 210)
        self.setCursor(Qt.PointingHandCursor)
        self.setAccessibleName("Start Scan")
        self._hover = False

    def enterEvent(self, event) -> None:
        self._hover = True
        self.update()

    def leaveEvent(self, event) -> None:
        self._hover = False
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHints(QPainter.Antialiasing | QPainter.TextAntialiasing)
        centre = QPointF(self.width() / 2, self.height() / 2)

        # Soft glow rings around the button.
        for radius, alpha in ((104, 28), (97, 40)):
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(255, 255, 255, alpha))
            painter.drawEllipse(centre, radius, radius)

        disc = QRadialGradient(centre - QPointF(0, 30), 120)
        disc.setColorAt(0, QColor("#5a5ee0" if not self._hover else "#6a6cf0"))
        disc.setColorAt(1, QColor("#2f2d9e"))
        painter.setBrush(disc)
        painter.setPen(QColor(255, 255, 255, 200))
        painter.drawEllipse(centre, 90, 90)

        ratio = self.devicePixelRatioF()
        icon = art_pixmap("scan", 64, ratio)
        painter.drawPixmap(QPointF(centre.x() - 32, centre.y() - 62), icon)

        font = QFont(self.font())
        font.setPixelSize(25)
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QColor("white"))
        painter.drawText(QRectF(0, centre.y() + 10, self.width(), 40),
                         Qt.AlignCenter, "Start Scan")


class ActionTile(QPushButton):
    """One of the four Quick Actions."""

    def __init__(self, label: str, icon: str) -> None:
        super().__init__()
        self.setObjectName("actionTile")
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(98)
        self.setAccessibleName(label)

        row = QHBoxLayout(self)
        row.setContentsMargins(12, 8, 12, 8)
        row.setSpacing(6)
        ratio = self.devicePixelRatioF()

        picture = QLabel()
        picture.setPixmap(art_pixmap(icon, 36, ratio))
        picture.setAttribute(Qt.WA_TransparentForMouseEvents)
        text = QLabel(label)
        text.setObjectName("actionText")
        text.setWordWrap(True)
        text.setAttribute(Qt.WA_TransparentForMouseEvents)
        arrow = QLabel()
        arrow.setPixmap(art_pixmap("arrow", 20, ratio))
        arrow.setAttribute(Qt.WA_TransparentForMouseEvents)

        row.addWidget(picture)
        row.addWidget(text, 1)
        row.addWidget(arrow)


class ScanCard(QFrame):
    page_requested = Signal(str)  # name of the page to open

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("scanCard")
        self.setMinimumHeight(352)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(24, 28, 24, 24)
        layout.setSpacing(0)
        layout.addWidget(self._scan_side(), 3)
        layout.addWidget(self._divider())
        layout.addWidget(self._actions_side(), 5)

    def _scan_side(self) -> QWidget:
        side = QWidget()
        column = QVBoxLayout(side)
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(8)

        button = ScanButton()
        button.clicked.connect(lambda: self.page_requested.emit("Scan"))
        caption = QLabel("Analyze your files and\ndiscover insights")
        caption.setObjectName("cardCaption")
        caption.setAlignment(Qt.AlignCenter)

        column.addStretch()
        column.addWidget(button, 0, Qt.AlignHCenter)
        column.addWidget(caption)
        column.addStretch()
        return side

    def _divider(self) -> QFrame:
        line = QFrame()
        line.setFixedWidth(1)
        line.setStyleSheet("background: rgba(255, 255, 255, 90);")
        return line

    def _actions_side(self) -> QWidget:
        side = QWidget()
        column = QVBoxLayout(side)
        column.setContentsMargins(24, 0, 0, 0)
        column.setSpacing(16)

        heading = QHBoxLayout()
        bolt = QLabel()
        bolt.setPixmap(art_pixmap("bolt", 26, self.devicePixelRatioF()))
        title = QLabel("Quick Actions")
        title.setObjectName("cardTitle")
        heading.addWidget(bolt)
        heading.addWidget(title)
        heading.addStretch()
        column.addLayout(heading)

        grid = QGridLayout()
        grid.setSpacing(12)
        for index, (label, icon, page) in enumerate(ACTIONS):
            tile = ActionTile(label, icon)
            tile.clicked.connect(lambda _=False, p=page: self.page_requested.emit(p))
            grid.addWidget(tile, index // 2, index % 2)
        column.addLayout(grid)
        column.addStretch()
        return side

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        shape = QPainterPath()
        shape.addRoundedRect(QRectF(self.rect()), 26, 26)

        fill = QLinearGradient(0, 0, self.width(), self.height() * 0.4)
        fill.setColorAt(0.00, QColor("#6a52f3"))
        fill.setColorAt(0.55, QColor("#6a82fa"))
        fill.setColorAt(1.00, QColor("#92d6fd"))
        painter.fillPath(shape, fill)