"""OpenAI-compatible streaming LLM client — response types and chunk parsing."""

from __future__ import annotations

from collections.abc import AsyncGenerator
from dataclasses import dataclass
import logging
from typing import TYPE_CHECKING, Any

logger = logging.getLogger("procoo_qt")

if TYPE_CHECKING:
    from openai import AsyncStream


# ------------------------------------------------------------------
#  LLM response types
# ------------------------------------------------------------------


@dataclass
class TokenUsage:
    """Token usage for one LLM API invocation.

    Attributes:
        input_tokens: Number of prompt tokens consumed.
        output_tokens: Number of completion tokens generated.
    """

    input_tokens: int
    output_tokens: int


@dataclass
class LLMResponse:
    """One streamed chunk of an LLM response.

    Attributes:
        content: Content block dicts with a ``"type"`` key (``"response"``,
            ``"thinking"``, or ``"tool_use"``), accumulated up to this chunk.
        usage: Token usage, present only on the chunk that carries it.
    """

    content: list[dict]
    usage: TokenUsage | None = None


# ------------------------------------------------------------------
#  OpenAI Model
# ------------------------------------------------------------------


class OpenAIModel:
    """OpenAI-compatible LLM client that always streams.

    Handles text, thinking, and tool_use content blocks.  No audio/video
    support.  Only the ``openai`` client type is supported.
    """

    def __init__(
        self,
        model_name: str,
        api_key: str | None = None,
        client_kwargs: dict[str, Any] | None = None,
    ) -> None:
        """Initialise the LLM client.

        Args:
            model_name: The model identifier passed to the OpenAI API
                (e.g. ``"gpt-4"``).
            api_key: Optional API key.  If ``None``, the client uses
                the ``OPENAI_API_KEY`` environment variable.
            client_kwargs: Extra keyword arguments forwarded to
                ``openai.AsyncClient``.
        """
        import openai

        self.model_name = model_name
        self.client = openai.AsyncClient(
            api_key=api_key,
            **(client_kwargs or {}),
        )

    # ------------------------------------------------------------------
    #  Public: Invoke
    # ------------------------------------------------------------------

    async def __call__(
        self,
        messages: list[dict],
        tools: list[dict] | None = None,
    ) -> AsyncGenerator[LLMResponse]:
        """Start a streaming chat completion.

        Args:
            messages: OpenAI-formatted message dicts.
            tools: Optional list of function-calling tool schemas.

        Returns:
            An ``AsyncGenerator[LLMResponse]`` yielding one response per chunk.

        Raises:
            ValueError: If ``messages`` is not a list or if any message
                is missing ``role`` / ``content`` keys.
        """
        if not isinstance(messages, list):
            raise ValueError(f"messages must be list, got {type(messages)}")
        if not all("role" in m and "content" in m for m in messages):
            raise ValueError("Each message must have 'role' and 'content' keys")

        api_kwargs: dict[str, Any] = {
            "model": self.model_name,
            "messages": messages,
            "stream": True,
            "stream_options": {"include_usage": True},
        }
        if tools:
            api_kwargs["tools"] = tools

        response = await self.client.chat.completions.create(**api_kwargs)
        return self._parse_stream_response(response)

    # ------------------------------------------------------------------
    #  Private: Parse stream response
    # ------------------------------------------------------------------

    async def _parse_stream_response(
        self,
        response: AsyncStream,
    ) -> AsyncGenerator[LLMResponse]:
        """Parse a streaming chat completion into ``LLMResponse`` chunks.

        Handles incremental text, thinking/reasoning content, and partial
        tool-call argument accumulation.  Yields an ``LLMResponse`` for each
        chunk that carries content.

        Args:
            response: The raw ``AsyncStream`` from the OpenAI client.

        Yields:
            ``LLMResponse`` objects with the accumulated content so far.
        """
        usage = None
        text = ""
        thinking = ""
        tool_calls: dict[int, dict] = {}
        contents: list = []

        async with response as stream:
            async for chunk in stream:
                if chunk.usage:
                    usage = TokenUsage(
                        input_tokens=chunk.usage.prompt_tokens,
                        output_tokens=chunk.usage.completion_tokens,
                    )
                if not chunk.choices:
                    if usage and contents:
                        yield LLMResponse(content=contents, usage=usage)
                    continue

                choice = chunk.choices[0]
                delta_reasoning = (
                    getattr(choice.delta, "reasoning", None)
                    or getattr(choice.delta, "reasoning_content", None)
                    or ""
                )
                thinking += delta_reasoning
                text += getattr(choice.delta, "content", None) or ""

                for tc in getattr(choice.delta, "tool_calls", None) or []:
                    func = getattr(tc, "function", None)
                    if func is None:
                        continue
                    if tc.index in tool_calls:
                        if func.arguments is not None:
                            tool_calls[tc.index]["input"] += func.arguments
                    else:
                        tool_calls[tc.index] = {
                            "type": "tool_use",
                            "id": tc.id,
                            "name": func.name,
                            "input": func.arguments or "",
                        }

                contents = []
                if thinking:
                    contents.append({"type": "thinking", "thinking": thinking})
                if text:
                    contents.append({"type": "response", "response": text})

                for tc in tool_calls.values():
                    contents.append(
                        {
                            "type": tc["type"],
                            "id": tc["id"],
                            "name": tc["name"],
                            "input": tc["input"],
                        }
                    )

                if contents:
                    yield LLMResponse(content=contents, usage=usage)
