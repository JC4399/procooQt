"""Automation event server — receives external HTTP events and runs automations.

External programs call ``POST /event/<event-name>`` to trigger every enabled
event-driven automation registered for that name.  The server runs on the
qasync event loop and therefore shares the app's single loop with the scheduler
and UI.  When ``auth.api_keys`` is configured, requests must present a matching
key via ``Authorization: Bearer <key>`` or the ``X-Api-Key`` header.  The server
binds ``127.0.0.1`` by default.
"""

from __future__ import annotations

from collections.abc import Callable
import logging
from typing import TYPE_CHECKING

from aiohttp import web

from ..util.http.server import LocalApiServer
from .models import AutomationResult

if TYPE_CHECKING:
    from .manager import AutomationManager
    from .runner import AutomationRunner

logger = logging.getLogger("procoo_qt")


class AutomationEventServer(LocalApiServer):
    """HTTP server dispatching named events to matching automations."""

    label = "Automation event server"

    def __init__(
        self,
        host: str,
        port: int,
        api_keys: list[str],
        manager: AutomationManager,
        runner: AutomationRunner,
        on_result: Callable[[AutomationResult], None],
    ) -> None:
        """Initialise the event server.

        Args:
            host: Interface to bind (e.g. ``"127.0.0.1"``).
            port: TCP port to listen on.
            api_keys: Accepted API keys; an empty list disables authentication.
            manager: Provides event-automation lookups and run-state recording.
            runner: Executes automations.
            on_result: Callback invoked with each completed result.
        """
        super().__init__(host, port, api_keys)
        self._manager = manager
        self._runner = runner
        self._on_result = on_result

    # ------------------------------------------------------------------
    #  Protected: Routes
    # ------------------------------------------------------------------

    def add_routes(self, app: web.Application) -> None:
        """Register the event endpoint (``/health`` comes from the base).

        Args:
            app: The aiohttp application being built.
        """
        app.router.add_post("/event/{name}", self._handle_event)

    # ------------------------------------------------------------------
    #  Private: Handlers
    # ------------------------------------------------------------------

    async def _handle_event(self, request: web.Request) -> web.Response:
        """Run enabled automations matching the event name in the URL.

        Args:
            request: The incoming ``POST /event/{name}`` request.

        Returns:
            JSON summary of executed results, or a 4xx error response.
        """
        payload = await self._authorize_and_read(request)
        if isinstance(payload, web.Response):
            return payload

        name = request.match_info.get("name", "")
        matches = [
            info
            for info in self._manager.get_event_automations(name)
            if self._manager.is_enabled(info.path)
        ]
        if not matches:
            return web.json_response(
                {"error": f"No enabled automation for event '{name}'."}, status=404
            )

        results = []
        for info in matches:
            result = await self._runner.run(info, payload)
            self._manager.record_run(info.path, result.timestamp)
            try:
                self._on_result(result)
            except Exception as callback_error:  # pragma: no cover - defensive
                logger.error("Automation result callback failed: %s", callback_error)
            results.append(
                {
                    "task": result.task,
                    "path": result.path,
                    "kind": result.kind.value,
                    "message": result.message,
                }
            )
        return web.json_response({"event": name, "results": results})
