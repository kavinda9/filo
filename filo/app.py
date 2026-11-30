"""Application start-up."""
import sys

from PySide6.QtWidgets import QApplication

from filo.main_window import MainWindow


def run() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("FILO")

    window = MainWindow()
    window.show()

    return app.exec()