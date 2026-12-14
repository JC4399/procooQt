"""``LocalApiServer`` — shared aiohttp base for the app's localhost servers.

The automation event server, the sub-agent bridge, and the control server all
bind a local port on the qasync loop, expose ``GET /health``, parse an optional
JSON body, and authenticate with ``Authorization: Bearer <key>`` or the
``X-Api-Key`` header.  This base owns that plumbing; a subclass only declares its
routes in :meth:`LocalApiServer.add_routes` and implements its handlers.
"""

from __future__ import annotations

import asyncio
from contextlib import suppress
import logging

from aiohttp import web

logger = logging.getLogger("procoo_qt")


class LocalApiServer:
    """Base class for a localhost aiohttp server with API-key authentication.

    Attributes:
        label: Human-readable server name used in log messages.
    """

    #: Human-readable server name used in log messages.
    label = "Local API server"

    def __init__(self, host: str, port: int, api_keys: list[str]) -> None:
        """Initialise the server.

        Args:
            host: Interface to bind (e.g. ``"127.0.0.1"``).
            port: TCP port to listen on.
            api_keys: Accepted API keys; an empty list disables authentication.
        """
        self._host = host
        self._port = port
        self._api_keys = list(api_keys)
        self._app_runner: web.AppRunner | None = None
        self._task: asyncio.Task[None] | None = None

    # ------------------------------------------------------------------
    #  Public: Lifecycle
    # ------------------------------------------------------------------

    def start(self) -> None:
        """Schedule the server startup on the running event loop."""
        if self._task is not None and not self._task.done():
            return
        self._task = asyncio.ensure_future(self._start())
        self._task.add_done_callback(self._on_start_done)

    async def stop(self) -> None:
        """Shut the HTTP server down and release the socket."""
        if self._app_runner is not None:
            await self._app_runner.cleanup()
            self._app_runner = None
        task = self._task
        self._task = None
        if task is not None and not task.done():
            task.cancel()
            with suppress(asyncio.CancelledError):
                await task
        logger.info("%s stopped", self.label)

    # ------------------------------------------------------------------
    #  Protected: Routes
    # ------------------------------------------------------------------

    def add_routes(self, app: web.Application) -> None:
        """Register this server's routes on *app* (``/health`` is added by the base).

        Args:
            app: The aiohttp application being built.
        """
        raise NotImplementedError

    # ------------------------------------------------------------------
    #  Private: Startup
    # ------------------------------------------------------------------

    async def _start(self) -> None:
        """Create the aiohttp application and bind the TCP site."""
        app = web.Application()
        app.router.add_get("/health", self._handle_health)
        self.add_routes(app)
        app_runner = web.AppRunner(app)
        await app_runner.setup()
        site = web.TCPSite(app_runner, self._host, self._port)
        await site.start()
        self._app_runner = app_runner
        auth = "api-key" if self._api_keys else "open"
        logger.info(
            "%s listening on http://%s:%s (%s)",
            self.label,
            self._host,
            self._port,
            auth,
        )

    def _on_start_done(self, task: asyncio.Task[None]) -> None:
        """Log an unexpected server startup failure.

        Args:
            task: The completed startup task.
        """
        if task.cancelled():
            return
        error = task.exception()
        if error is not None:
            logger.error("%s failed to start: %s", self.label, error)

    # ------------------------------------------------------------------
    #  Private: Handlers
    # ------------------------------------------------------------------

    async def _handle_health(self, request: web.Request) -> web.Response:
        """Return a simple liveness response.

        Args:
            request: The incoming request (unused).

        Returns:
            A JSON ``{"status": "ok"}`` response.
        """
        return web.json_response({"status": "ok"})

    # ------------------------------------------------------------------
    #  Private: Request helpers
    # ------------------------------------------------------------------

    async def _authorize_and_read(self, request: web.Request) -> dict | web.Response:
        """Authenticate a request and read its JSON body.

        Args:
            request: The incoming request.

        Returns:
            The payload dict, or the 401/400 error response to send back.
        """
        if not self._authorized(request):
            return web.json_response({"error": "unauthorized"}, status=401)
        payload = await self._read_payload(request)
        if payload is None:
            return web.json_response({"error": "invalid JSON body"}, status=400)
        return payload

    async def _read_payload(self, request: web.Request) -> dict | None:
        """Read an optional JSON object body from the request.

        Args:
            request: The incoming request.

        Returns:
            A payload dict (empty when no body), or ``None`` when the body is
            present but not valid JSON.  A valid non-object body is wrapped as
            ``{"data": <body>}`` so handlers always receive a dict.
        """
        if not request.can_read_body:
            return {}
        try:
            data = await request.json()
        except Exception:
            return None
        if isinstance(data, dict):
            return data
        return {"data": data}

    def _authorized(self, request: web.Request) -> bool:
        """Return whether the request carries an accepted API key.

        Args:
            request: The incoming request.

        Returns:
            ``True`` when authentication is disabled or the key matches.
        """
        if not self._api_keys:
            return True
        return self._extract_key(request) in self._api_keys

    @staticmethod
    def _extract_key(request: web.Request) -> str:
        """Extract the API key from the Authorization or ``X-Api-Key`` header.

        Args:
            request: The incoming request.

        Returns:
            The presented key, or an empty string.
        """
        auth = request.headers.get("Authorization", "")
        if auth.lower().startswith("bearer "):
            return auth[len("bearer ") :].strip()
        return request.headers.get("X-Api-Key", "").strip()
