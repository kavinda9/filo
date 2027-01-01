"""The Storage Overview card with the donut chart."""
import shutil
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget,
)

from filo.icons import art_pixmap

GIB = 1024 ** 3
USED_COLOUR = QColor("#8a4fe0")
FREE_COLOUR = QColor("#5bb8f5")


@dataclass
class DiskInfo:
    total: int
    used: int

    @property
    def free(self) -> int:
        return self.total - self.used

    @property
    def used_percent(self) -> int:
        return round(self.used * 100 / self.total) if self.total else 0

    @property
    def free_percent(self) -> int:
        return 100 - self.used_percent


def read_disk_info() -> DiskInfo | None:
    """Space on the drive that holds the user's files, or None if unknown."""
    try:
        usage = shutil.disk_usage(Path.home().anchor or "/")
    except OSError:
        return None
    return DiskInfo(total=usage.total, used=usage.used)


def format_size(size: int) -> str:
    gb = size / GIB
    return f"{gb:.0f} GB" if gb >= 10 else f"{gb:.1f} GB"


class DonutChart(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setFixedSize(176, 176)
        self._used_fraction = 0.0
        self._total_text = "–"

    def set_values(self, used_fraction: float, total_text: str) -> None:
        self._used_fraction = max(0.0, min(1.0, used_fraction))
        self._total_text = total_text
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHints(QPainter.Antialiasing | QPainter.TextAntialiasing)
        thickness = 28
        ring = QRectF(self.rect()).adjusted(
            thickness / 2, thickness / 2, -thickness / 2, -thickness / 2)

        pen = QPen(FREE_COLOUR, thickness)
        pen.setCapStyle(Qt.FlatCap)
        painter.setPen(pen)
        painter.drawEllipse(ring)

        # Used space starts at the top and runs clockwise.
        pen.setColor(USED_COLOUR)
        painter.setPen(pen)
        painter.drawArc(ring, 90 * 16, round(-self._used_fraction * 360 * 16))

        centre = QRectF(self.rect())
        big = QFont(self.font())
        big.setPixelSize(26)
        big.setBold(True)
        painter.setFont(big)
        painter.setPen(QColor("#14123f"))
        painter.drawText(centre.adjusted(0, -16, 0, 0), Qt.AlignCenter,
                         self._total_text)
        small = QFont(self.font())
        small.setPixelSize(16)
        painter.setFont(small)
        painter.setPen(QColor("#4a4870"))
        painter.drawText(centre.adjusted(0, 36, 0, 0), Qt.AlignCenter, "Total")


class StorageCard(QFrame):
    def __init__(self, info: DiskInfo | None = None) -> None:
        super().__init__()
        self.setObjectName("storageCard")
        self.setFixedWidth(320)
        self.setMinimumHeight(352)
        self.setAccessibleName("Storage Overview")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(26, 24, 26, 24)
        layout.setSpacing(16)

        heading = QHBoxLayout()
        icon = QLabel()
        icon.setPixmap(art_pixmap("storage", 26, self.devicePixelRatioF()))
        title = QLabel("Storage Overview")
        title.setObjectName("storageTitle")
        heading.addWidget(icon)
        heading.addWidget(title)
        heading.addStretch()
        layout.addLayout(heading)

        self._chart = DonutChart()
        layout.addWidget(self._chart, 0, Qt.AlignHCenter)

        self._legend = QHBoxLayout()
        self._legend.setSpacing(12)
        layout.addLayout(self._legend)
        layout.addStretch()

        self.show_info(read_disk_info() if info is None else info)

    def show_info(self, info: DiskInfo | None) -> None:
        if info is None or info.total <= 0:
            self._chart.set_values(0, "N/A")
            self._set_legend(None, None)
            return
        self._chart.set_values(info.used / info.total, format_size(info.total))
        self._set_legend(("Used", info.used, info.used_percent),
                         ("Free", info.free, info.free_percent))

    def _set_legend(self, used, free) -> None:
        while self._legend.count():
            item = self._legend.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        if used is None:
            note = QLabel("Disk space is not available.")
            note.setObjectName("legendValue")
            self._legend.addWidget(note)
            return
        for colour, (name, size, percent) in (
                (USED_COLOUR, used), (FREE_COLOUR, free)):
            group = QWidget()
            row = QHBoxLayout(group)
            row.setContentsMargins(0, 0, 0, 0)
            row.setSpacing(8)
            dot = QLabel()
            dot.setFixedSize(14, 14)
            dot.setStyleSheet(
                f"background: {colour.name()}; border-radius: 7px;")
            text = QLabel(f"<b>{name}</b><br>{format_size(size)} ({percent}%)")
            text.setObjectName("legendValue")
            row.addWidget(dot, 0, Qt.AlignTop)
            row.addWidget(text)
            self._legend.addWidget(group)

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(QPen(QColor("#ebe8ff"), 1))
        painter.setBrush(QColor("white"))
        painter.drawRoundedRect(QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5),
                                26, 26)