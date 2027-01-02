"""The Insights card."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout

from filo.card import Card
from filo.icons import art_pixmap

# (icon, text after the number, colour of the number)
ROWS = [
    ("layers", "Duplicate Files Found", "#14123f"),
    ("relationships", "Related Projects Detected", "#14123f"),
    ("clock_orange", "Outdated Versions", "#e8501e"),
]


class InsightsCard(Card):
    def __init__(self, counts: tuple[int, int, int] = (0, 0, 0)) -> None:
        super().__init__()
        self.setMinimumHeight(210)
        self.setAccessibleName("Insights")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 16)
        layout.setSpacing(14)

        ratio = self.devicePixelRatioF()
        heading = QHBoxLayout()
        heading.setSpacing(10)
        icon = QLabel()
        icon.setPixmap(art_pixmap("sparkle", 28, ratio))
        title = QLabel("Insights")
        title.setObjectName("smallCardTitle")
        heading.addWidget(icon)
        heading.addWidget(title)
        heading.addStretch()
        layout.addLayout(heading)
        layout.addSpacing(4)

        self._labels: list[QLabel] = []
        for icon_name, _, _ in ROWS:
            row = QHBoxLayout()
            row.setSpacing(14)
            picture = QLabel()
            picture.setPixmap(art_pixmap(icon_name, 28, ratio))
            text = QLabel()
            text.setObjectName("insightText")
            text.setTextFormat(Qt.RichText)
            row.addWidget(picture)
            row.addWidget(text, 1)
            layout.addLayout(row)
            self._labels.append(text)
        layout.addStretch()
        self.set_counts(counts)

    def set_counts(self, counts: tuple[int, int, int]) -> None:
        for label, count, (_, words, colour) in zip(self._labels, counts, ROWS):
            label.setText(
                f'<span style="color:{colour}">{count}</span> {words}')