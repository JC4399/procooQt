"""Shared headless-agent driver for automations and sub-agents.

Both an automation's ``ctx.ask`` and a sub-agent run create a temporary chat,
start one agent turn, drain its event queue until the turn finishes, and read the
final assistant message.  This module owns that loop so the two callers cannot
drift apart.
"""

from __future__ import annotations

import asyncio
from collections.abc import Callable
import logging
from typing import Any

logger = logging.getLogger("procoo_qt")


async def run_headless_agent(
    agent: Any,
    prompt: str,
    images: list[str] | None = None,
    *,
    on_event: Callable[[dict], None] | None = None,
) -> str:
    """Run one headless agent turn and drain its event queue.

    Args:
        agent: The live headless ``Agent``.
        prompt: The user message to send.
        images: Optional data-URL images attached to the first user message.
        on_event: Optional callback invoked for every drained event (used to
            build an automation's run log).

    Returns:
        The last error brief emitted by the agent, or an empty string when the
        turn completed without an error event.

    Raises:
        asyncio.CancelledError: When the caller cancels the turn; the agent task
            is cancelled before the error propagates.
    """
    task = asyncio.ensure_future(agent.run(prompt, images))
    error_message = ""
    try:
        while not task.done() or not agent.event_queue.empty():
            try:
                event = await asyncio.wait_for(agent.event_queue.get(), timeout=0.1)
            except TimeoutError:
                if not task.done():
                    continue
                break
            if on_event is not None:
                on_event(event)
            if event.get("type") == "error":
                error_message = str(event.get("brief") or event.get("detail") or "Agent error")
        if not task.done():
            await task
    except asyncio.CancelledError:
        if not task.done():
            task.cancel()
        raise
    return error_message


def last_assistant_text(agent: Any) -> str:
    """Return the last non-empty assistant message text.

    Args:
        agent: The live headless ``Agent``.

    Returns:
        The assistant text (plain string or joined multimodal text parts), or an
        empty string when no assistant message carries text.
    """
    for message in reversed(agent.messages):
        if message.get("role") != "assistant":
            continue
        content = message.get("content")
        if isinstance(content, str) and content.strip():
            return content.strip()
        if isinstance(content, list):
            parts = [
                part.get("text", "")
                for part in content
                if isinstance(part, dict) and part.get("type") == "text"
            ]
            text = "".join(parts).strip()
            if text:
                return text
    return ""
