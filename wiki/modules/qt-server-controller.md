# qt.server_controller — ServerController

Source: `src/qt/server_controller.py`

## Purpose

Lifecycle owner for one localhost HTTP server. The control server and the
sub-agent bridge differ only in how they are built, so one controller
parameterised by a factory replaces the two near-identical controllers that used
to live in `control_controller.py` and `subagent_controller.py`. Neither server
is exposed to QML; [`ProcooQtUI`](qt-ui.md) owns both instances.

## Deliverables

- `ServerController(factory, label, parent)` — `build()` / `start()` /
  `async stop()`.

## Steps / Flow

1. `ProcooQtUI` constructs one controller per server with a factory closure
   (`_build_control_server`, `_build_subagent_server`).
2. `build()` calls the factory; the sub-agent factory returns `None` when
   `subagent.enabled` is false.
3. `start()` starts a non-`None` server on the running loop.
4. `ProcooQtUI.shutdown_async()` awaits `stop()` on both.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `def __init__(self, factory: Callable[[], LocalApiServer \| None], label: str, parent: QObject \| None = None) -> None` | server factory, log label, parent | `None` | stores the factory and label | — |
| `def build(self) -> None` | — | `None` | `self._server = self._factory()` | may log "disabled by config" |
| `@Slot() def start(self) -> None` | — | `None` | starts the server when present | — |
| `async def stop(self) -> None` | — | `None` | awaits `self._server.stop()` | — |
