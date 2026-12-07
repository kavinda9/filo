"""The navigation bar on the left."""
from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QButtonGroup, QFrame, QLabel, QPushButton, QVBoxLayout,
)

from filo.icons import icon
from filo.resources import asset_path

MAIN_PAGES = ["Home", "Scan", "Organize", "Graph", "Settings"]
ALL_PAGES = MAIN_PAGES + ["About"]


class Sidebar(QFrame):
    page_selected = Signal(int)

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("sidebar")
        self.setFixedWidth(200)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 20, 14, 20)
        layout.setSpacing(8)
        layout.addWidget(self._logo())
        layout.addSpacing(18)

        self._group = QButtonGroup(self)
        for index, name in enumerate(ALL_PAGES):
            if name == "About":
                layout.addSpacing(24)
                layout.addWidget(self._divider())
                layout.addSpacing(24)
            button = QPushButton(f"   {name}")
            button.setIcon(icon(name))
            button.setIconSize(QSize(26, 26))
            button.setCheckable(True)
            button.setCursor(Qt.PointingHandCursor)
            self._group.addButton(button, index)
            layout.addWidget(button)
        layout.addStretch()

        self._group.idClicked.connect(self.page_selected)
        self._group.button(0).setChecked(True)

    def select_page(self, index: int) -> None:
        """Highlight a page button and tell the window to open that page."""
        self._group.button(index).setChecked(True)
        self.page_selected.emit(index)
    
    def _logo(self) -> QLabel:
        label = QLabel()
        label.setAlignment(Qt.AlignCenter)
        pixmap = QPixmap(str(asset_path("image1.png")))
        if pixmap.isNull():  # image missing: show the name instead
            label.setText("FILO")
            label.setStyleSheet(
                "color: white; font-size: 32px; font-weight: bold;")
        else:
            # Draw at the screen's pixel density so the logo stays sharp.
            ratio = self.devicePixelRatioF()
            scaled = pixmap.scaledToWidth(
                round(150 * ratio), Qt.SmoothTransformation)
            scaled.setDevicePixelRatio(ratio)
            label.setPixmap(scaled)
        return label

    def _divider(self) -> QFrame:
        line = QFrame()
        line.setObjectName("divider")
        line.setFixedHeight(1)
        return line