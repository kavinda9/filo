"""The Home page. We add one section at a time."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

from filo.home_header import HomeHeader
from filo.scan_card import ScanCard
from filo.storage_card import StorageCard


class HomePage(QWidget):
    page_requested = Signal(str)  # name of a page to open

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("page")
        self.setAttribute(Qt.WA_StyledBackground)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(HomeHeader())

        # Cards sit in a row. Later stages add more cards next to this one.
        row = QHBoxLayout()
        row.setContentsMargins(40, 0, 40, 0)
        scan_card = ScanCard()
        scan_card.page_requested.connect(self.page_requested)
        row.setSpacing(20)
        row.addWidget(scan_card, 1)
        row.addWidget(StorageCard())
        layout.addLayout(row)
        layout.addStretch()