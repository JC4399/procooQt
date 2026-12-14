"""Shared background-task scheduling for the Qt controllers.

Every controller schedules fire-and-forget coroutines on the GUI event loop and
must keep a strong reference until the task finishes.  :func:`spawn` owns that
bookkeeping plus the failure log, so a failing background task is never silently
swallowed.
"""

from __future__ import annotations

import asyncio
from collections.abc import Coroutine
import logging
from typing import Any

logger = logging.getLogger("procoo_qt")


def spawn(
    tasks: set[asyncio.Task[Any]],
    coro: Coroutine[Any, Any, Any],
    *,
    label: str,
) -> asyncio.Task[Any]:
    """Schedule *coro* on the running loop and track it in *tasks*.

    Args:
        tasks: The caller's live-task set; completed tasks are discarded from it.
        coro: The coroutine to schedule.
        label: Controller name used in the failure log line.

    Returns:
        The scheduled task.
    """
    task = asyncio.ensure_future(coro)
    tasks.add(task)
    task.add_done_callback(tasks.discard)
    task.add_done_callback(lambda done: _log_failure(done, label))
    return task


def _log_failure(task: asyncio.Task[Any], label: str) -> None:
    """Log an unexpected background task failure.

    Args:
        task: The completed task.
        label: Controller name used in the log line.
    """
    if task.cancelled():
        return
    error = task.exception()
    if error is not None:
        logger.error("%s background task failed: %s", label, error)
