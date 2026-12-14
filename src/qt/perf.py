"""Optional performance logging for the chat render pipeline.

Set ``PROCOO_PERF_LOG=1`` before launching the app to emit ``[perf]`` lines for
plan application, streaming updates, and worker event handling.  With the
variable unset every helper is a no-op.
"""

from __future__ import annotations

import logging
import os
import time

logger = logging.getLogger("procoo_qt")

PERF_LOG = os.environ.get("PROCOO_PERF_LOG", "").strip().lower() in {"1", "true", "yes"}


def perf_start() -> float | None:
    """Return a monotonic timestamp for performance logging.

    Returns:
        ``time.perf_counter()`` when performance logging is enabled, otherwise
        ``None``.
    """
    return time.perf_counter() if PERF_LOG else None


def perf_elapsed_ms(started: float | None) -> float:
    """Return elapsed milliseconds from a performance timestamp.

    Args:
        started: Timestamp from :func:`perf_start`, or ``None`` when disabled.

    Returns:
        Elapsed milliseconds, or ``0.0`` when performance logging is disabled.
    """
    return 0.0 if started is None else (time.perf_counter() - started) * 1000.0
