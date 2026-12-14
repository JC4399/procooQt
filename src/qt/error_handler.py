"""Toast notification hub for the Qt UI.

A controller emits its own ``toast_requested`` signal; :class:`ErrorNotifier` is the
single hub :class:`~src.qt.ui.ProcooQtUI` exposes to QML as ``toasts`` and connects
every controller's signal to. The QML ``ToastHost`` component renders the result.
"""

from __future__ import annotations

from PySide6.QtCore import QObject, Signal

TOAST_ERROR = "error"
TOAST_WARNING = "warning"
TOAST_INFO = "info"


class ErrorNotifier(QObject):
    """Relays ``(message, level)`` toast requests to the QML toast host."""

    #: ``(message, level)`` where level is one of the ``TOAST_*`` constants.
    toast_requested = Signal(str, str)
