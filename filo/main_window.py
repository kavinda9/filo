"""The FILO main window."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QMainWindow, QScrollArea, QStackedWidget,
    QVBoxLayout, QWidget,
)

from filo.home_page import HomePage
from filo.sidebar import ALL_PAGES, Sidebar
from filo.theme import STYLE


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("FILO")
        self.resize(1400, 840)
        self.setMinimumSize(1360, 640)
        self.setStyleSheet(STYLE)

        sidebar = Sidebar()
        pages = QStackedWidget()
        for name in ALL_PAGES:
            if name == "Home":
                home = HomePage()
                home.page_requested.connect(
                    lambda page: sidebar.select_page(ALL_PAGES.index(page)))
                pages.addWidget(self._scrolling(home))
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

    def _scrolling(self, page: QWidget) -> QScrollArea:
        """Let a page scroll up and down when the window is short."""
        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setFrameShape(QFrame.NoFrame)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        area.setWidget(page)
        return area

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