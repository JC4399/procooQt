"""Global chat manager that creates and tracks ``Agent`` instances."""

from __future__ import annotations

import logging

from .agent import Agent

logger = logging.getLogger("procoo_qt")


class ChatManager:
    """Factory and registry for ``Agent`` objects keyed by chat ID.

    Attributes:
        chats: Dictionary mapping chat IDs to live ``Agent`` instances.
    """

    def __init__(self) -> None:
        self.chats: dict[str, Agent] = {}

    def create_chat(
        self,
        chat_id: str,
        model: dict | None = None,
        activated_skill_contents: list[dict] | None = None,
        tool_functions: list[dict] | None = None,
        tool_config: dict[str, str] | None = None,
        skills_dir: str = "",
        system_message: str = "You are a helpful assistant.",
        initial_messages: list[dict] | None = None,
        summary_prompt: str = "",
        chat_limits: dict | None = None,
        tool_env: dict[str, str] | None = None,
        media_dir: str = "",
    ) -> Agent:
        """Create (or replace) an ``Agent`` and register it.

        Args:
            chat_id: Unique chat identifier.
            model: LLM configuration dict (model_name, api_key, api_base).
            activated_skill_contents: List of skill-content dicts for activated skills.
            tool_functions: List of tool-definition dicts (name, script_path, …).
            tool_config: Per-tool mode mapping (``"allow"``, ``"ask"``, ``"block"``).
            skills_dir: Path to the skills directory.
            system_message: Base system prompt for the agent.
            initial_messages: Optional list of role/content dicts to seed
                the conversation history and agent memory with.
            summary_prompt: Instruction used when summarizing an over-limit chat.
            chat_limits: Optional ``{"max_bytes": int, "max_tokens": int}``
                compaction limits.
            tool_env: Optional environment variables added to tool subprocesses.
            media_dir: Optional root directory for disk-backed multimodal media.

        Returns:
            The newly created ``Agent``.
        """
        if chat_id in self.chats:
            self.remove_chat(chat_id)

        chat = Agent(
            chat_id=chat_id,
            model=model or {},
            activated_skill_contents=activated_skill_contents or [],
            tool_functions=tool_functions or [],
            tool_config=tool_config or {},
            skills_dir=skills_dir,
            system_message=system_message,
            initial_messages=initial_messages,
            summary_prompt=summary_prompt,
            chat_limits=chat_limits,
            tool_env=tool_env,
            media_dir=media_dir,
        )
        self.chats[chat_id] = chat
        return chat

    # ------------------------------------------------------------------
    #  Public: Lookup
    # ------------------------------------------------------------------

    def get_chat(self, chat_id: str) -> Agent | None:
        """Retrieve a live chat by ID, or ``None`` if not found."""
        return self.chats.get(chat_id)

    # ------------------------------------------------------------------
    #  Public: Lifecycle
    # ------------------------------------------------------------------

    def remove_chat(self, chat_id: str) -> None:
        """Remove and discard a chat without error if missing."""
        self.chats.pop(chat_id, None)


chat_manager = ChatManager()
