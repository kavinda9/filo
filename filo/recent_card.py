"""The Recent Analysis card."""
from dataclasses import dataclass

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget,
)

from filo.card import Card
from filo.icons import art_pixmap

MAX_ROWS = 3


@dataclass
class AnalysisEntry:
    folder: str
    when: str       # text such as "Today, 2:15 PM"
    ok: bool = True


class RecentCard(Card):
    page_requested = Signal(str)

    def __init__(self, entries: list[AnalysisEntry] | None = None) -> None:
        super().__init__()
        self.setMinimumHeight(210)
        self.setAccessibleName("Recent Analysis")

        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(24, 20, 24, 16)
        self._layout.setSpacing(0)

        heading = QHBoxLayout()
        heading.setSpacing(10)
        icon = QLabel()
        icon.setPixmap(art_pixmap("clock", 28, self.devicePixelRatioF()))
        title = QLabel("Recent Analysis")
        title.setObjectName("smallCardTitle")
        view_all = QPushButton("View All  →")
        view_all.setObjectName("linkButton")
        view_all.setCursor(Qt.PointingHandCursor)
        view_all.clicked.connect(lambda: self.page_requested.emit("Scan"))
        heading.addWidget(icon)
        heading.addWidget(title)
        heading.addStretch()
        heading.addWidget(view_all)
        self._layout.addLayout(heading)
        self._layout.addSpacing(8)

        self._rows = QVBoxLayout()
        self._rows.setSpacing(0)
        self._layout.addLayout(self._rows)
        self._layout.addStretch()
        self.show_entries(entries or [])

    def show_entries(self, entries: list[AnalysisEntry]) -> None:
        while self._rows.count():
            item = self._rows.takeAt(0)
            widget = item.widget()
            if widget:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        if not entries:
            note = QLabel("No scans yet.\nPress Start Scan to analyse a folder.")
            note.setObjectName("emptyNote")
            note.setAlignment(Qt.AlignCenter)
            self._rows.addWidget(note)
            return
        for index, entry in enumerate(entries[:MAX_ROWS]):
            if index:
                line = QFrame()
                line.setFixedHeight(1)
                line.setStyleSheet("background: #eceaf8;")
                self._rows.addWidget(line)
            self._rows.addWidget(self._row(entry))

    def _row(self, entry: AnalysisEntry) -> QWidget:
        row = QWidget()
        layout = QHBoxLayout(row)
        layout.setContentsMargins(0, 9, 0, 9)
        layout.setSpacing(12)
        ratio = self.devicePixelRatioF()
        folder = QLabel()
        folder.setPixmap(art_pixmap("organize", 30, ratio))
        name = QLabel(entry.folder)
        name.setObjectName("rowName")
        when = QLabel(entry.when)
        when.setObjectName("rowTime")
        layout.addWidget(folder)
        layout.addWidget(name, 1)
        layout.addWidget(when)
        if entry.ok:
            tick = QLabel()
            tick.setPixmap(art_pixmap("check", 24, ratio))
            layout.addWidget(tick)
        return row