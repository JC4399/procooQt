# util.http.server — LocalApiServer

Source: `src/util/http/server.py`

## Purpose

Shared aiohttp plumbing for the app's three localhost servers — the
[automation event server](automation-server.md), the [sub-agent
bridge](subagent.md), and the [control server](control-server.md). All three
bind a local port on the qasync loop, expose `GET /health`, parse an optional
JSON body, and authenticate with `Authorization: Bearer <key>` or the
`X-Api-Key` header. The base owns that; a subclass only declares its routes and
implements its handlers.

## Deliverables

- `LocalApiServer` base class with start/stop lifecycle, `/health`, JSON body
  parsing, and API-key authentication.
- One `_authorize_and_read` helper that collapses the auth + payload preamble
  every handler used to repeat.

## Steps / Flow

1. `start()` schedules `_start()` on the running loop and logs a startup
   failure through `_on_start_done`.
2. `_start()` builds the aiohttp application, registers `/health` plus the
   subclass's `add_routes(app)`, and binds a `TCPSite`.
3. A handler calls `_authorize_and_read(request)`; it returns either the parsed
   payload dict or the 401/400 response to send back.
4. `stop()` cleans the `AppRunner` up and cancels the startup task.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `def __init__(self, host: str, port: int, api_keys: list[str]) -> None` | host, port, accepted keys (empty disables auth) | `None` | stores host/port/keys | — |
| `def start(self) -> None` | — | `None` | `asyncio.ensure_future(self._start())` once | schedules the startup task |
| `async def stop(self) -> None` | — | `None` | `AppRunner.cleanup()`, cancel the task | logs `"<label> stopped"` |
| `def add_routes(self, app: web.Application) -> None` | the application being built | `None` | subclass hook | raises `NotImplementedError` in the base |
| `async def _start(self) -> None` | — | `None` | `/health` + `add_routes`, `AppRunner`, `TCPSite` | logs the listening URL and auth mode |
| `def _on_start_done(self, task) -> None` | completed startup task | `None` | logs an unexpected exception | — |
| `async def _handle_health(self, request) -> web.Response` | request | `{"status": "ok"}` | — | — |
| `async def _authorize_and_read(self, request) -> dict \| web.Response` | request | payload dict **or** a 401/400 response | `_authorized` → `_read_payload` | — |
| `async def _read_payload(self, request) -> dict \| None` | request | payload dict, or `None` for an unreadable body | empty dict without a body; non-object JSON is wrapped as `{"data": …}` | — |
| `def _authorized(self, request) -> bool` | request | `True` when auth is off or the key matches | — | — |
| `@staticmethod def _extract_key(request) -> str` | request | presented key or `""` | `Authorization: Bearer` or `X-Api-Key` | — |
