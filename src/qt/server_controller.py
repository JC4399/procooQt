"""``ServerController`` — lifecycle owner for one localhost HTTP server.

The control server and the sub-agent bridge differ only in how they are built,
so one controller parameterised by a factory replaces two near-identical ones.
Neither server is exposed to QML.
"""

from __future__ import annotations

from collections.abc import Callable
import logging

from PySide6.QtCore import QObject, Slot

from ..util.http.server import LocalApiServer

logger = logging.getLogger("procoo_qt")


class ServerController(QObject):
    """Builds, starts, and stops one :class:`LocalApiServer`.

    Attributes:
        label: Human-readable server name used in log messages.
    """

    def __init__(
        self,
        factory: Callable[[], LocalApiServer | None],
        label: str,
        parent: QObject | None = None,
    ) -> None:
        """Initialise the controller.

        Args:
            factory: Builds the server from config, or returns ``None`` when the
                server is disabled.
            label: Human-readable server name used in log messages.
            parent: Optional Qt parent object.
        """
        super().__init__(parent)
        self._factory = factory
        self._label = label
        self._server: LocalApiServer | None = None

    # ------------------------------------------------------------------
    #  Builder
    # ------------------------------------------------------------------

    def build(self) -> None:
        """Construct the server from config (not yet started)."""
        self._server = self._factory()

    # ------------------------------------------------------------------
    #  Slots: Start / Stop
    # ------------------------------------------------------------------

    @Slot()
    def start(self) -> None:
        """Start the HTTP server on the running event loop."""
        if self._server is not None:
            self._server.start()

    async def stop(self) -> None:
        """Stop the HTTP server and release its socket."""
        if self._server is not None:
            await self._server.stop()
