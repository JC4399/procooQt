"""``ChatPanelModel`` — per-panel view model for one chat panel.

Each visible split panel owns one instance. It exposes the panel's active chat,
its tab model, and the runtime state (busy / approval / tokens / loading) that QML
binds to, so up to four panels can render and interact independently.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from PySide6.QtCore import Property, QObject, Signal, Slot

from .models.chat_tab_model import ChatTabModel
from .models.transcript_list_model import TranscriptListModel

if TYPE_CHECKING:
    from .chat_state import ChatState


@dataclass(frozen=True)
class PanelRuntime:
    """Snapshot of the runtime values one panel shows for its active chat.

    Attributes:
        busy: Whether the active chat is generating.
        approval_visible: Whether the approval bar is shown.
        approval_text: The approval prompt text.
        input_tokens: Context (input) token count.
        output_tokens: Cumulative output token count.
        loading: Whether the rebuild overlay is showing.
        activated_count: Number of activated skills.
        allow_count: Number of allow-mode tools.
        ask_count: Number of ask-mode tools.
        block_count: Number of block-mode tools.
        model_name: LLM model name selected for the active chat.
    """

    busy: bool = False
    approval_visible: bool = False
    approval_text: str = ""
    input_tokens: int = 0
    output_tokens: int = 0
    loading: bool = False
    activated_count: int = 0
    allow_count: int = 0
    ask_count: int = 0
    block_count: int = 0
    model_name: str = ""

    @classmethod
    def from_state(cls, state: ChatState | None, default_model: str) -> PanelRuntime:
        """Build a snapshot from a chat's GUI state.

        Args:
            state: The active chat's state, or ``None`` for an empty panel.
            default_model: Configured model name used when the chat has none.

        Returns:
            The runtime snapshot (all defaults when *state* is ``None``).
        """
        if state is None:
            return cls()
        return cls(
            busy=state.is_busy,
            approval_visible=bool(state.pending_tool_info),
            approval_text=state.approval_text,
            input_tokens=state.true_input_tokens,
            output_tokens=state.true_output_cum,
            loading=state.is_loading,
            activated_count=state.activated_count,
            allow_count=state.allow_count,
            ask_count=state.ask_count,
            block_count=state.block_count,
            model_name=state.model_name or default_model,
        )


class ChatPanelModel(QObject):
    """View model for one chat panel (active chat, tabs, and runtime state)."""

    active_chat_changed = Signal()
    runtime_changed = Signal()

    def __init__(
        self,
        index: int,
        model_provider: Callable[[str], QObject],
        parent: QObject | None = None,
    ) -> None:
        """Initialise the panel model.

        Args:
            index: The panel's fixed slot id in the workspace (0-based).
            model_provider: Callable resolving a chat id to its stable
                ``ChatListModel`` (creating it on demand).
            parent: Optional Qt parent object.
        """
        super().__init__(parent)
        self._index = index
        self._model_provider = model_provider
        self._active_chat_id = ""
        self._tab_model = ChatTabModel(self)
        self._transcript_model = TranscriptListModel(self)
        self._runtime = PanelRuntime()

    # ------------------------------------------------------------------
    #  Properties
    # ------------------------------------------------------------------

    @Property(str, notify=active_chat_changed)
    def activeChatId(self) -> str:  # noqa: N802
        """Return the panel's active chat id."""
        return self._active_chat_id

    @Property(QObject, constant=True)
    def tabModel(self) -> ChatTabModel:  # noqa: N802
        """Return the panel's chat tab model."""
        return self._tab_model

    @Property(QObject, constant=True)
    def transcriptModel(self) -> TranscriptListModel:  # noqa: N802
        """Return the model of chat ids that own a live transcript view."""
        return self._transcript_model

    @Property(bool, notify=runtime_changed)
    def busy(self) -> bool:
        """Return whether the active chat is generating."""
        return self._runtime.busy

    @Property(bool, notify=runtime_changed)
    def approvalVisible(self) -> bool:  # noqa: N802
        """Return whether the approval bar is shown for the active chat."""
        return self._runtime.approval_visible

    @Property(str, notify=runtime_changed)
    def approvalText(self) -> str:  # noqa: N802
        """Return the approval prompt text for the active chat."""
        return self._runtime.approval_text

    @Property(int, notify=runtime_changed)
    def inputTokens(self) -> int:  # noqa: N802
        """Return the active chat's context (input) token count."""
        return self._runtime.input_tokens

    @Property(int, notify=runtime_changed)
    def outputTokens(self) -> int:  # noqa: N802
        """Return the active chat's cumulative output token count."""
        return self._runtime.output_tokens

    @Property(bool, notify=runtime_changed)
    def loading(self) -> bool:
        """Return whether the active chat's rebuild overlay is showing."""
        return self._runtime.loading

    @Property(int, notify=runtime_changed)
    def activatedCount(self) -> int:  # noqa: N802
        """Return the active chat's activated skill count."""
        return self._runtime.activated_count

    @Property(int, notify=runtime_changed)
    def allowCount(self) -> int:  # noqa: N802
        """Return the active chat's allow-mode tool count."""
        return self._runtime.allow_count

    @Property(int, notify=runtime_changed)
    def askCount(self) -> int:  # noqa: N802
        """Return the active chat's ask-mode tool count."""
        return self._runtime.ask_count

    @Property(int, notify=runtime_changed)
    def blockCount(self) -> int:  # noqa: N802
        """Return the active chat's block-mode tool count."""
        return self._runtime.block_count

    @Property(str, notify=runtime_changed)
    def modelName(self) -> str:  # noqa: N802
        """Return the LLM model name selected for the active chat."""
        return self._runtime.model_name

    # ------------------------------------------------------------------
    #  Setters (called by the session controller on the GUI thread)
    # ------------------------------------------------------------------

    def set_panel(
        self,
        active_chat_id: str,
        tabs: list[dict[str, Any]],
        tabs_active_id: str | None,
        states: dict[str, Any],
    ) -> None:
        """Update the active chat and the tab rows.

        Only emits when the active chat actually changed; the tab model
        self-dedupes, so re-pushing an unchanged panel is a no-op.

        Args:
            active_chat_id: The panel's active chat id, or an empty string.
            tabs: Enriched chat summaries for this panel's tabs.
            tabs_active_id: The active chat id within the tab model.
            states: Per-chat states used to derive blink flags.
        """
        active_changed = self._active_chat_id != active_chat_id
        self._active_chat_id = active_chat_id
        self._tab_model.set_chats(tabs, tabs_active_id, states)
        if active_changed:
            self.active_chat_changed.emit()

    def update_tab(self, chat_id: str, status: str, blinking: bool) -> None:
        """Update one tab's status/blink without rebuilding the panel.

        Args:
            chat_id: The chat whose tab to update.
            status: The new :class:`ChatStatus` string.
            blinking: Whether the tab dot should pulse.
        """
        self._tab_model.update_chat(chat_id, status, blinking)

    def set_transcripts(self, chat_ids: list[str]) -> None:
        """Update which chats keep a live transcript view.

        Args:
            chat_ids: Chat ids that should have a live transcript, in order.
        """
        self._transcript_model.set_ids(chat_ids)

    @Slot(str, result=QObject)
    def chatModelFor(self, chat_id: str) -> QObject | None:  # noqa: N802
        """Return the stable chat list model for a chat id.

        Args:
            chat_id: The chat whose model to return.

        Returns:
            The chat's ``ChatListModel``.
        """
        return self._model_provider(chat_id)

    def set_runtime(self, state: ChatState | None, default_model: str) -> None:
        """Update the runtime display values for the active chat.

        Emits ``runtime_changed`` only when at least one value differs, so an
        untouched panel is not invalidated by another panel's refresh.

        Args:
            state: The active chat's GUI state, or ``None`` for an empty panel.
            default_model: Configured model name used when the chat has none.
        """
        runtime = PanelRuntime.from_state(state, default_model)
        if runtime == self._runtime:
            return
        self._runtime = runtime
        self.runtime_changed.emit()
