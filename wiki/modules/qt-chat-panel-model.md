# qt.chat_panel_model — per-panel view model

Source: `src/qt/chat_panel_model.py`

## Purpose

One `ChatPanelModel` per panel **slot** (`SessionController.MAX_PANELS = 4`). It
exposes the panel's active chat, its tab model, and the runtime values QML binds
to, so up to four panels render and interact independently. `SessionController`
owns and updates these objects; QML reads them through `session.panelAt(slot)`.
Slots are fixed, so a panel keeps its model object as it moves, and QML never
rebuilds a panel delegate that only changed position.

## Deliverables

- `PanelRuntime` — a frozen dataclass snapshot of the runtime values one panel
  shows (`busy`, approval, tokens, `loading`, skill/tool counts, `modelName`),
  built by `PanelRuntime.from_state(state, default_model)`.
- `ChatPanelModel(QObject)` with:
  - `activeChatId`, `tabModel` — the panel's chat and tabs.
  - `transcriptModel` — chat ids that keep a live `ChatTranscript.qml` view.
  - `busy`, `approvalVisible`, `approvalText`, `loading` — per-chat runtime.
  - `inputTokens`, `outputTokens` — live true token accounting (no estimate).
  - `activatedCount`, `allowCount`, `askCount`, `blockCount` — config summary.
  - `modelName` — LLM model selected for the active chat.
- `set_panel(...)`, `set_runtime(state, default_model)`, `update_tab(...)`,
  `set_transcripts(...)`, and `chatModelFor(...)` used by `SessionController` and
  QML. The chat-model provider is injected in `__init__`.

## Signals

| Signal | Meaning |
|---|---|
| `active_chat_changed` | The active chat id changed (notify for `activeChatId`) |
| `runtime_changed` | Any runtime display value changed (notify for `busy`, `approval*`, tokens, `loading`, counts, `modelName`) |

The two signals are split so a runtime-only update (e.g. a token tick) does not
invalidate the `activeChatId` binding, and so an untouched panel is not
invalidated by another panel's refresh.

## Properties

| Property | Type | Notify | Meaning |
|---|---|---|---|
| `activeChatId` | `str` | `active_chat_changed` | The panel's active chat id (or `""`) |
| `tabModel` | `ChatTabModel` | constant | The panel's chat tabs (never reassigned) |
| `transcriptModel` | `TranscriptListModel` | constant | Chat ids that keep a live transcript view |
| `busy` | `bool` | `runtime_changed` | Active chat generating |
| `approvalVisible` / `approvalText` | `bool` / `str` | `runtime_changed` | Pending tool approval |
| `inputTokens` / `outputTokens` | `int` | `runtime_changed` | Context / cumulative output tokens |
| `loading` | `bool` | `runtime_changed` | Switch-rebuild overlay showing |
| `activatedCount` / `allowCount` / `askCount` / `blockCount` | `int` | `runtime_changed` | Skill/tool counts for the active chat |
| `modelName` | `str` | `runtime_changed` | LLM model name for the active chat |

## Steps / Flow

- `SessionController._sync_panels` calls `set_panel(active_chat_id, tabs,
  tabs_active_id, states)`, `set_transcripts(ids)`, then
  `set_runtime(*self._panel_state(active))` for each panel. All setters are
  compare-and-emit: an unchanged panel emits nothing, so a refresh driven by one
  chat does not disturb the other panels.
- `set_transcripts` is fed the panel's active chat plus one warm chat
  (`SessionController._panel_transcript_ids`). `ChatPanel.qml` instantiates one
  `ChatTranscript` per id and keeps both materialized, so switching between them
  does not rebuild delegates. Other cached chats keep their Python model only.
- `chatModelFor(chat_id)` resolves an id to its stable `ChatListModel` through
  the provider injected at construction (`ChatController.model_for`).
- `SessionController.refresh_chat_panels(chat_id)` (driven by both
  `ChatController.chat_state_changed` and `chat_tokens_changed`) updates the tab
  dot's status/blink via `update_tab(...)` in every panel that owns the chat, and
  refreshes the runtime values of the panel currently showing it — so a
  `token_usage` event updates the token bar without a separate token-only path.
- `set_panel` emits `active_chat_changed` only when the id actually changes;
  `set_runtime` emits `runtime_changed` only when the snapshot differs.
  `update_tab` emits only the tab model's role-scoped `dataChanged` so the tab
  delegate (and its blink animation) is not recreated.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `@classmethod def from_state(cls, state: ChatState \| None, default_model: str) -> PanelRuntime` | chat state (or `None` for an empty panel), config default model | runtime snapshot | reads the state's fields; `model_name` falls back to `default_model` | — |
| `def __init__(self, index: int, model_provider: Callable[[str], QObject], parent: QObject \| None = None) -> None` | panel slot, chat-model provider, parent | `None` | init fields + `ChatTabModel` + `TranscriptListModel` | — |
| `def set_panel(self, active_chat_id, tabs, tabs_active_id, states) -> None` | active chat, tab summaries, active tab id, states | `None` | compare active → store → `tab_model.set_chats(...)` (incremental) → emit `active_chat_changed` only on change | No-op when unchanged; tab model self-dedupes |
| `def set_runtime(self, state: ChatState \| None, default_model: str) -> None` | active chat's state, config default model | `None` | `PanelRuntime.from_state` → compare → emit `runtime_changed` | No-op when unchanged |
| `def update_tab(self, chat_id: str, status: str, blinking: bool) -> None` | chat, `ChatStatus`, blink flag | `None` | `tab_model.update_chat(...)` | Role-scoped `dataChanged` only; no panel rebuild |
| `def set_transcripts(self, chat_ids: list[str]) -> None` | chat ids with a live transcript | `None` | `transcript_model.set_ids(...)` | Incremental; no reset when unchanged |
| `@Slot(str, result=QObject)`<br>`def chatModelFor(self, chat_id: str) -> QObject \| None` | chat id | stable `ChatListModel` | delegate to the injected provider | Creates the model on demand via `ChatController.model_for` |
