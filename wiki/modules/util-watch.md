# util.watch — DebouncedDirWatcher

Source: `src/util/watch.py`

## Purpose

Debounced `watchdog` directory watching shared by the
[skill manager](skill-manager.md) and the [automation manager](automation-manager.md).
Both watch their directory tree on a background thread and refresh only after a
quiet period; this module owns the observer, the debounce timer, and the
callback list so the two managers cannot drift apart.

## Deliverables

- `DebouncedDirWatcher` — one observer thread, one debounce timer, any number of
  callbacks.
- Callbacks run on the watchdog thread, so a caller that owns UI state must
  marshal to its own thread (both managers emit a Qt signal from the callback).

## Steps / Flow

1. A manager constructs the watcher with its root directory (and optionally a
   `should_ignore` predicate) and registers a callback per window.
2. `start()` creates the `Observer`, schedules a recursive watch, and runs the
   observer on a daemon thread.
3. Each filesystem event that passes `should_ignore` restarts the debounce
   timer.
4. After `debounce_sec` of quiet, `_fire()` invokes every registered callback.
5. `stop()` cancels the timer, stops and joins the observer, and drops the
   callbacks.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `def __init__(self, root: Path, *, debounce_sec: float = 0.5, should_ignore: Callable[[str], bool] \| None = None) -> None` | watched directory, quiet period, optional event filter | `None` | stores config; does not start | — |
| `def add_callback(self, callback: Callable[[], None]) -> None` | zero-arg callable | `None` | appends unless already registered | — |
| `def start(self) -> None` | — | `None` | builds the observer + daemon thread | no-op while running |
| `def stop(self) -> None` | — | `None` | cancels the timer, stops/joins the observer | clears the callbacks |
| `def _schedule(self) -> None` | — | `None` | cancels and restarts the debounce timer under a lock | — |
| `def _fire(self) -> None` | — | `None` | invokes a snapshot of the callbacks | callbacks run on the watchdog thread |
