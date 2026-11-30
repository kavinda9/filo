"""The FILO main window."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QMainWindow


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("FILO")
        self.resize(1100, 700)

        label = QLabel("FILO\nYour files. Better organized.")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("font-size: 28px; font-weight: bold;")
        self.setCentralWidget(label)