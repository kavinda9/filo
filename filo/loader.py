"""Run start-up tasks and move the loading bar."""
from collections.abc import Callable

from PySide6.QtCore import QElapsedTimer, QObject, QTimer, Signal


class StartupLoader(QObject):
    """Runs one task at a time and reports progress.

    The bar never runs ahead of the real work. It also takes at least
    ``minimum_ms`` to fill, so the screen does not just flash past.
    """

    progress_changed = Signal(float)
    finished = Signal()
    failed = Signal(str)

    def __init__(self, tasks: list[Callable[[], None]],
                 minimum_ms: int = 2500, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._tasks = list(tasks)
        self._total = len(self._tasks)
        self._done = 0
        self._minimum_ms = max(1, minimum_ms)
        self._clock = QElapsedTimer()
        self._timer = QTimer(self)
        self._timer.setInterval(16)
        self._timer.timeout.connect(self._tick)

    def start(self) -> None:
        self._clock.start()
        self._timer.start()

    def _tick(self) -> None:
        if self._done < self._total:
            try:
                self._tasks[self._done]()
            except Exception as error:  # show any start-up problem to the user
                self._timer.stop()
                self.failed.emit(f"{type(error).__name__}: {error}")
                return
            self._done += 1

        work = self._done / self._total if self._total else 1.0
        time = min(1.0, self._clock.elapsed() / self._minimum_ms)
        progress = min(work, time)
        self.progress_changed.emit(progress)

        if progress >= 1.0:
            self._timer.stop()
            self.finished.emit()