# qt.perf — optional performance logging

Source: `src/qt/perf.py`

## Purpose

Optional `[perf]` logging for the chat render pipeline. Set
`PROCOO_PERF_LOG=1` before launching the app to emit timings for plan
application, streaming updates, and worker event handling; with the variable
unset every helper is a no-op. [`ChatController`](qt-chat-controller.md) and
[`ChatWorker`](chat-worker.md) share this module instead of each carrying a copy.

## Deliverables

- `PERF_LOG` — whether the environment variable enables logging.
- `perf_start()` / `perf_elapsed_ms(started)` — a start timestamp and the
  elapsed milliseconds.

## Steps / Flow

1. A hot path calls `perf_start()`; it returns `None` when logging is off.
2. The path finishes inside `try/finally` and logs through `logger.info` only
   `if PERF_LOG:`.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `PERF_LOG: bool` | — | `True` when `PROCOO_PERF_LOG` is `1`/`true`/`yes` | read once at import | — |
| `def perf_start() -> float \| None` | — | `time.perf_counter()` or `None` | — | — |
| `def perf_elapsed_ms(started: float \| None) -> float` | timestamp or `None` | elapsed ms (`0.0` when disabled) | — | — |
