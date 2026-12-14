# chat.headless — headless agent driver

Source: `src/chat/headless.py`

## Purpose

An automation's `ctx.ask()` and a sub-agent run both create a temporary chat,
start one agent turn, drain its event queue until the turn finishes, and read the
final assistant message. This module owns that loop so the two callers cannot
drift apart (the automation copy used to drop multimodal assistant content).

## Deliverables

- `run_headless_agent(agent, prompt, images=None, *, on_event=None)` — runs one
  turn and returns the last error brief (empty on success).
- `last_assistant_text(agent)` — the last non-empty assistant message text,
  handling both plain strings and multimodal content lists.

## Steps / Flow

1. `run_headless_agent` schedules `agent.run(prompt, images)`.
2. It drains `agent.event_queue` until the task is done and the queue is empty,
   calling `on_event` for every event and remembering the last `error` brief.
3. On cancellation it cancels the agent task before re-raising.
4. The caller reads `last_assistant_text(agent)` and maps an error brief or an
   empty reply to its own failure (an `AutomationError`, or an errored
   `SubAgentRecord`).

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `async def run_headless_agent(agent: Any, prompt: str, images: list[str] \| None = None, *, on_event: Callable[[dict], None] \| None = None) -> str` | live agent, user message, optional data-URL images, optional event callback | last error brief, or `""` | drain loop with a 0.1 s `wait_for` timeout | `asyncio.CancelledError` (agent task cancelled first) |
| `def last_assistant_text(agent: Any) -> str` | live agent | assistant text or `""` | walks `agent.messages` in reverse, joining `text` parts of a multimodal message | — |
