# qt.tasks — background task scheduling

Source: `src/qt/tasks.py`

## Purpose

Every controller schedules fire-and-forget coroutines on the GUI event loop and
must keep a strong reference until the task finishes. `spawn` owns that
bookkeeping plus the failure log, so a failing background task is never silently
swallowed (the session and chat controllers used to drop the log entirely).

## Deliverables

- `spawn(tasks, coro, *, label)` — schedule a coroutine, track it, and log an
  unexpected failure with the controller's label.

## Steps / Flow

1. A controller's `_spawn(coro)` wrapper calls `spawn(self._tasks, coro, label=…)`.
2. `spawn` creates the task, adds it to the caller's set, and registers two done
   callbacks: one discards it from the set, one logs a failure.
3. `_log_failure` ignores cancelled tasks and logs `task.exception()` when set.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `def spawn(tasks: set[asyncio.Task[Any]], coro: Coroutine[Any, Any, Any], *, label: str) -> asyncio.Task[Any]` | caller's live-task set, coroutine, controller label | the scheduled task | `ensure_future`, track, add done callbacks | logs `"<label> background task failed: …"` |
| `def _log_failure(task: asyncio.Task[Any], label: str) -> None` | completed task, label | `None` | skips cancelled tasks, logs the exception | — |
