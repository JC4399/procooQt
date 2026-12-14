"""``DebouncedDirWatcher`` — debounced ``watchdog`` directory watching.

The skill and automation managers both watch their directory tree on a
background thread and refresh only after a quiet period.  This module owns that
plumbing; the managers keep their public ``start_watching`` / ``stop_watching``
facade.
"""

from __future__ import annotations

from collections.abc import Callable
import logging
from pathlib import Path
import threading
from typing import Any

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

logger = logging.getLogger("procoo_qt")


class DebouncedDirWatcher:
    """Watch a directory tree and fire callbacks after a quiet period.

    Callbacks run on the watchdog thread, so a caller that owns UI state must
    marshal to its own thread (e.g. by emitting a Qt signal).

    Attributes:
        root: The directory watched recursively.
        debounce_sec: Quiet period after the last event before callbacks fire.
    """

    def __init__(
        self,
        root: Path,
        *,
        debounce_sec: float = 0.5,
        should_ignore: Callable[[str], bool] | None = None,
    ) -> None:
        """Initialise the watcher (not started).

        Args:
            root: The directory to watch recursively.
            debounce_sec: Quiet period after the last event before callbacks fire.
            should_ignore: Optional predicate receiving an event's source path;
                return ``True`` to drop the event.
        """
        self.root = root
        self.debounce_sec = debounce_sec
        self._should_ignore = should_ignore
        self._callbacks: list[Callable[[], None]] = []
        self._observer: Any | None = None
        self._thread: threading.Thread | None = None
        self._timer: threading.Timer | None = None
        self._lock = threading.Lock()

    # ------------------------------------------------------------------
    #  Public: Lifecycle
    # ------------------------------------------------------------------

    def add_callback(self, callback: Callable[[], None]) -> None:
        """Register a callback, ignoring a callback that is already registered.

        Args:
            callback: Zero-argument callable invoked after a quiet period.
        """
        if callback not in self._callbacks:
            self._callbacks.append(callback)

    def start(self) -> None:
        """Start watching; a second call while running is a no-op."""
        if self._observer is not None:
            return

        watcher = self

        class _EventHandler(FileSystemEventHandler):
            """Debounced event handler — resets the timer on each event."""

            def on_any_event(self, event: Any) -> None:
                src = event.src_path if hasattr(event, "src_path") else ""
                if watcher._should_ignore is not None and watcher._should_ignore(str(src)):
                    return
                watcher._schedule()

        observer = Observer()
        observer.schedule(_EventHandler(), str(self.root), recursive=True)
        self._observer = observer

        def _run_observer() -> None:
            observer.start()
            try:
                while observer.is_alive():
                    observer.join(1)
            except (KeyboardInterrupt, SystemExit):
                pass

        self._thread = threading.Thread(target=_run_observer, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        """Stop the watcher and drop every registered callback."""
        if self._observer is None:
            return

        with self._lock:
            if self._timer is not None:
                self._timer.cancel()
                self._timer = None

        observer = self._observer
        observer.stop()
        observer.join(timeout=2)

        self._observer = None
        self._thread = None
        self._callbacks = []

    # ------------------------------------------------------------------
    #  Private: Debounce
    # ------------------------------------------------------------------

    def _schedule(self) -> None:
        """Schedule a debounced callback run when a file change is detected."""
        with self._lock:
            if self._timer is not None:
                self._timer.cancel()
            self._timer = threading.Timer(self.debounce_sec, self._fire)
            self._timer.start()

    def _fire(self) -> None:
        """Invoke every registered callback after a debounce period."""
        with self._lock:
            callbacks = list(self._callbacks)
        for callback in callbacks:
            callback()
