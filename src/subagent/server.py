"""Sub-agent HTTP server — local bridge from tool scripts to headless agents.

Tool scripts are subprocesses and cannot access the in-process chat manager, so
they call this small aiohttp server instead.  It binds localhost by default and
reuses the same API-key scheme as the automation and control servers.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from aiohttp import web
from pydantic import ValidationError

from ..util.error.types import SubAgentError
from ..util.http.server import LocalApiServer
from .models import SubAgentSpec

if TYPE_CHECKING:
    from .manager import SubAgentManager

logger = logging.getLogger("procoo_qt")


class SubAgentServer(LocalApiServer):
    """HTTP server exposing the run and health endpoints."""

    label = "Sub-agent server"

    def __init__(
        self,
        host: str,
        port: int,
        api_keys: list[str],
        manager: SubAgentManager,
    ) -> None:
        """Initialise the server.

        Args:
            host: Interface to bind (e.g. ``"127.0.0.1"``).
            port: TCP port to listen on.
            api_keys: Accepted API keys; an empty list disables authentication.
            manager: The manager that runs sub-agents.
        """
        super().__init__(host, port, api_keys)
        self._manager = manager

    # ------------------------------------------------------------------
    #  Protected: Routes
    # ------------------------------------------------------------------

    def add_routes(self, app: web.Application) -> None:
        """Register the run endpoint (``/health`` comes from the base).

        Args:
            app: The aiohttp application being built.
        """
        app.router.add_post("/subagents/run", self._handle_run)

    # ------------------------------------------------------------------
    #  Private: Handlers
    # ------------------------------------------------------------------

    async def _handle_run(self, request: web.Request) -> web.Response:
        """Run one sub-agent and block until it finishes.

        Args:
            request: A ``POST /subagents/run`` request carrying a spec body.

        Returns:
            ``{"text", "error", "log_path"}``, or a 4xx error.
        """
        payload = await self._authorize_and_read(request)
        if isinstance(payload, web.Response):
            return payload
        try:
            spec = SubAgentSpec(**payload)
            record = await self._manager.run(spec)
        except (ValidationError, TypeError) as validation_error:
            return web.json_response({"error": str(validation_error)}, status=400)
        except SubAgentError as agent_error:
            return web.json_response(
                {"error": agent_error.brief, "detail": agent_error.detail},
                status=400,
            )
        return web.json_response(
            {
                "text": record.text,
                "error": record.error,
                "log_path": record.log_path,
            }
        )
