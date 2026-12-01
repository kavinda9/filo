"""Application start-up."""
import sys
from pathlib import Path

from PySide6.QtCore import QStandardPaths, QTimer
from PySide6.QtWidgets import QApplication, QMessageBox

from filo.loader import StartupLoader
from filo.main_window import MainWindow
from filo.splash import SplashScreen


def create_data_folder() -> None:
    """Make the per-user folder where FILO will keep its database."""
    location = QStandardPaths.writableLocation(QStandardPaths.AppDataLocation)
    Path(location).mkdir(parents=True, exist_ok=True)


def run() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("FILO")

    splash = SplashScreen()
    splash.show()

    windows: list[MainWindow] = []
    # Later steps add their real start-up work to this list.
    loader = StartupLoader([
        create_data_folder,
        lambda: windows.append(MainWindow()),
    ])

    def open_main_window() -> None:
        windows[0].show()
        splash.close()

    def report_failure(message: str) -> None:
        splash.close()
        QMessageBox.critical(None, "FILO could not start", message)
        app.exit(1)

    loader.progress_changed.connect(splash.set_progress)
    # A short pause lets people see the full bar.
    loader.finished.connect(lambda: QTimer.singleShot(250, open_main_window))
    loader.failed.connect(report_failure)
    loader.start()
    return app.exec()