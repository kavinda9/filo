"""The FILO main window."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout, QLabel, QMainWindow, QStackedWidget, QVBoxLayout, QWidget,
)

from filo.home_page import HomePage
from filo.sidebar import ALL_PAGES, Sidebar
from filo.theme import STYLE


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("FILO")
        self.resize(1280, 760)
        self.setMinimumSize(1000, 640)
        self.setStyleSheet(STYLE)

        sidebar = Sidebar()
        pages = QStackedWidget()
        for name in ALL_PAGES:
            if name == "Home":
                pages.addWidget(HomePage())
            else:
                pages.addWidget(self._placeholder(name))
        sidebar.page_selected.connect(pages.setCurrentIndex)

        root = QWidget()
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(sidebar)
        layout.addWidget(pages, 1)
        self.setCentralWidget(root)

    def _placeholder(self, name: str) -> QWidget:
        """A temporary page. We will replace these one by one."""
        page = QWidget()
        page.setObjectName("page")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(40, 40, 40, 40)
        title = QLabel(name)
        title.setObjectName("pageTitle")
        layout.addWidget(title, 0, Qt.AlignTop | Qt.AlignLeft)
        return page