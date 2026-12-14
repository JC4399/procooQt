# chat.llm — OpenAIModel & response types

Source: `src/chat/llm.py`

## Purpose

OpenAI-compatible chat communication layer: response dataclasses
(`TokenUsage`, `LLMResponse`) and a streaming-only `OpenAIModel` client.

## Deliverables

- `TokenUsage` (input/output tokens).
- `LLMResponse` (content blocks + usage).
- `OpenAIModel` — `AsyncClient` wrapper returning an
  `AsyncGenerator[LLMResponse]`.

## Content block format

`LLMResponse.content` is a list of block dicts with a `type` key:

| Type | Fields | Produced from |
|---|---|---|
| `thinking` | `{thinking}` | reasoning deltas |
| `response` | `{response}` | text deltas |
| `tool_use` | `{id, name, input}` | tool-call deltas |

## Steps / Flow

### Streaming (`_parse_stream_response`)

1. Accumulate `thinking`, `text`, and `tool_calls` (by index) across chunks.
2. Capture `usage` from the final chunk (`stream_options.include_usage`).
3. Build content blocks per chunk and `yield LLMResponse`.


1. Read `reasoning`/`reasoning_content`, `content`, and `tool_calls`.
2. Repair tool-call arguments with `_json_loads_with_repair`.
3. Return a single `LLMResponse` with usage.

## Function Reference

### `TokenUsage`

| Field | Type | Description |
|---|---|---|
| `input_tokens` | `int` | prompt tokens |
| `output_tokens` | `int` | completion tokens |

### `LLMResponse`

| Field | Type | Description |
|---|---|---|
| `content` | `list[dict]` | content blocks |
| `usage` | `TokenUsage \| None` | optional usage |

### `OpenAIModel.__init__`

| | |
|---|---|
| Signature | `def __init__(self, model_name: str, api_key: str \| None = None, client_kwargs: dict[str, Any] \| None = None) -> None` |
| Inputs | `model_name` — model id; `api_key` — optional key (defaults to env); `client_kwargs` — extra `AsyncClient` args (e.g. `base_url`); `generate_kwargs` — merged into every request. |
| Output | `None` |
| Side effects | builds `openai.AsyncClient`. |

### `OpenAIModel.__call__`

| | |
|---|---|
| Signature | `async def __call__(self, messages, tools=None) -> AsyncGenerator[LLMResponse]` |
| Inputs | `messages` — OpenAI message dicts; `tools` — tool schemas. |
| Output | `AsyncGenerator[LLMResponse]`. |
| Flow | validate messages → build `api_kwargs` (always `stream=True` + `stream_options`) → add tools → `client.chat.completions.create` → parse. |
| Raises | `ValueError` if messages not a list or missing `role`/`content`. |


| Function | Signature | Purpose |
|---|---|---|
| `_json_loads_with_repair` | `(json_str: str) -> dict \| list` | `json_repair` + `json.loads`. |
| `_try_parse_json_dict` | `(json_str: str) -> dict \| list` | try plain parse, fall back to repair. |
