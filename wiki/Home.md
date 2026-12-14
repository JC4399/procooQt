# ProcooQt — Qt Wiki

Procoo is a **Qt Quick / QML multi-panel chat UI** for interactive LLM agent
work. A **session** is a unit of work that owns a split-window layout of **chat**
panels; each panel has its own tab bar, skill dock, and config/token bar. Users
pick "skills" (bundles of instructions + tool scripts), configure per-tool
permissions, and converse with an LLM agent that can execute those tools via
subprocess with an approval workflow. The front end is QML views driven by
Python controllers and list models on a single `qasync` event loop.

## What the app does

- **Skill discovery** — recursively scans a `capabilities/skills/` directory for
  `SKILL.md` files and auto-infers tool schemas from Python scripts via AST.
- **Sessions & chats** — a *session* groups chats and remembers its split
  layout; each *chat* is a conversation persisted as JSON. The title bar holds a
  session selector; chats live in per-panel tab bars.
- **Split workspace** — up to four equal-width chat panels per session; drag a
  tab onto a panel half to split, onto another tab bar to regroup.
- **Tool approval workflow** — every tool call is tagged `allow` / `ask` /
  `block`; `ask` mode pauses generation until the user approves or denies.
- **Streaming chat** — thinking/reasoning, response text, and tool calls are
  rendered live as cards with token counts.
- **Automatic summarization** — when a chat exceeds a configured size or token
  limit, the agent summarizes the history and starts a new chat from it.
- **Automations** — `capabilities/automations/<name>/AUTOMATION.py` scripts run
  on a cron schedule or on an external HTTP event; they may call the LLM through
  the app's agent loop.
- **Sub-agents** — the optional `subagent` skill runs one headless agent over a
  localhost HTTP bridge. The sub-agent gets its own prompt, model, skills, and
  tool whitelist; its full history is logged, while the tool returns only the
  answer and the transcript path.
- **Notifications** — run results appear as log/info/error cards with unread
  badges, Confirm/Debug actions, and a searchable history.
- **Presets & editor** — save/load skill+tool config presets, a
  syntax-highlighted code editor with a file tree, and a chat panel to edit
  files with the agent.

## Feature highlights

| Feature | Where |
|---|---|
| Split workspace + title-bar session selector (QML) | [`qt-ui`](modules/qt-ui.md) |
| Drag-and-drop file paths into a chat panel input | [`file-drop-flow`](flows/file-drop-flow.md) |
| Per-session multi-window (primary + secondary windows) | [`qt-window-manager`](modules/qt-window-manager.md) |
| Native edge resize + Aero Snap for the frameless window | [`qt-native-frame`](modules/qt-native-frame.md) |
| qasync Qt-timer leak workaround (streaming handle exhaustion) | [`qt-qasync-timer-fix`](modules/qt-qasync-timer-fix.md) |
| Per-panel chat model (busy/approval/tokens/config counts) | [`qt-chat-panel-model`](modules/qt-chat-panel-model.md) |
| ReAct agent loop + subprocess tool execution | [`chat-agent`](modules/chat-agent.md) |
| Tool approval (allow/ask/block) | [`flows/tool-approval-flow`](flows/tool-approval-flow.md) |
| Live incremental chat model (`QAbstractListModel`) | [`qt-chat-controller`](modules/qt-chat-controller.md) |
| Independent per-chat worker threads | [`chat-worker`](modules/chat-worker.md) |
| Pure render pipeline (plan + streaming bodies) | [`chat-render`](modules/chat-render.md) |
| Disk-backed multimodal media (base64 → file refs) | [`chat-media`](modules/chat-media.md) |
| Automatic chat summarization on size/token limit | [`qt-chat-controller`](modules/qt-chat-controller.md) |
| Skill discovery + AST schema inference | [`skill-manager`](modules/skill-manager.md) |
| Automation discovery + scheduling + event server | [`automation-manager`](modules/automation-manager.md) · [`automation-scheduler`](modules/automation-scheduler.md) · [`automation-server`](modules/automation-server.md) |
| Automation execution + headless agent bridge | [`automation-runner`](modules/automation-runner.md) |
| Optional sub-agents (headless agents, tool whitelist, chat-style logs) | [`subagent`](modules/subagent.md) · [`chat-headless`](modules/chat-headless.md) · [`subagent-flow`](flows/subagent-flow.md) |
| External session/window control server (Obsidian integration) | [`control-server`](modules/control-server.md) · [`qt-server-controller`](modules/qt-server-controller.md) |
| Notifications + unread badges + history | [`notification`](modules/notification.md) · [`qt-notification-controller`](modules/qt-notification-controller.md) |
| Preset store | [`skill-preset`](modules/skill-preset.md) |
| Code editor + `QSyntaxHighlighter` | [`qt-editor-controller`](modules/qt-editor-controller.md) |
| Selectable markdown rendering | [`qt-markdown`](modules/qt-markdown.md) |
| LaTeX math in responses (in-memory, no files) | [`qt-latex`](modules/qt-latex.md) |

## Getting started

```
src/app.py            # entry point (qasync loop + QML bootstrap)
config/config.yaml    # paths, LLM, event/control/sub-agent servers
capabilities/skills/       # skill library (SKILL.md + scripts/)
capabilities/automations/  # automation scripts (AUTOMATION.py)
storage/              # sessions.json + chat_index.json + chats/ + media/ + automations.json + notifications.json
git/                  # portable MinGit (installed, gitignored)
```

The optional `subagent` skill lives at
`capabilities/skills/basic/subagent/` and calls `subagent.host` /
`subagent.port` from `config/config.yaml`.

### Installing

`install_procoo_qt.bat` is a standalone installer. It downloads the latest
MinGit release to `<install-dir>/procooQt/git`, clones
`https://github.com/JC4399/procooQt.git` into `<install-dir>/procooQt`, and
then runs `uv python install 3.14.7` / `uv sync` and creates
`config/config.yaml` plus `storage/`. When the script already sits inside a
checkout, it installs in place. All Git calls use `git/cmd/git.exe` directly,
so nothing is added to the global environment; `git/` is gitignored.

The project pins CPython 3.14.7 in `.python-version` and uses PySide6 6.11.x.
The GIL remains enabled.

`update_procoo_qt.bat` lives in the checkout, runs
`git/cmd/git.exe pull --ff-only`, then `uv sync`. It leaves `config.yaml` and
`storage/` untouched.

Run from `procooQt/`:

```
uv run python -m src.app
```

or double-click `start_procoo_qt.bat` (activates `.venv` and runs the same
module). `capabilities_dir` points at `./capabilities`;
`skills_dir`/`automations_dir` are derived from it; `storage_dir` points at
`procooQt/storage/`.

## Documentation map

### Overview

- [Architecture](01-Architecture.md) — subsystems, data flow, key concepts.
- [Configuration](02-Configuration.md) — `config.yaml` schema and loading.

### Cross-module flows

- [Agent turn flow](flows/agent-turn-flow.md)
- [File drop flow](flows/file-drop-flow.md)
- [Tool approval flow](flows/tool-approval-flow.md)
- [Chat lifecycle flow](flows/chat-lifecycle-flow.md)
- [Config sync flow](flows/config-sync-flow.md)
- [Skill discovery flow](flows/skill-discovery-flow.md)
- [Automation run flow](flows/automation-run-flow.md)
- [Sub-agent flow](flows/subagent-flow.md)
- [Event server flow](flows/event-server-flow.md)
- [Obsidian session flow](flows/obsidian-session-flow.md)
- [Notification lifecycle flow](flows/notification-lifecycle-flow.md)

### Module reference

| Package | Pages |
|---|---|
| `src/` | [app](modules/app.md) |
| `src/config/` | [manager](modules/config-manager.md) |
| `src/chat/` | [agent](modules/chat-agent.md) · [llm](modules/chat-llm.md) · [headless](modules/chat-headless.md) · [manager](modules/chat-manager.md) · [store](modules/chat-store.md) · [media](modules/chat-media.md) |
| `src/skill/` | [manager](modules/skill-manager.md) · [models](modules/skill-models.md) · [preset](modules/skill-preset.md) |
| `src/automation/` | [manager](modules/automation-manager.md) · [runner](modules/automation-runner.md) · [scheduler](modules/automation-scheduler.md) · [server](modules/automation-server.md) |
| `src/subagent/` | [models/manager/server](modules/subagent.md) |
| `src/control/` | [server](modules/control-server.md) |
| `src/qml/` | [components](modules/qml-components.md) — `AppShell`, `MonoText`, `FlatSurface`, `FlatTextField`, `FlatComboBox`, `FlatButton`, `SearchBar`, `NotificationList` |
| `src/notification/` | [models/store/manager](modules/notification.md) |
| `src/util/` | [error](modules/util-error.md) · [log](modules/util-log.md) · [tokens](modules/util-tokens.md) · [venv](modules/util-venv.md) · [http-server](modules/util-http-server.md) · [watch](modules/util-watch.md) · [json-store](modules/util-json-store.md) |
| `src/qt/` | [ui](modules/qt-ui.md) · [window-manager](modules/qt-window-manager.md) · [server-controller](modules/qt-server-controller.md) · [tasks](modules/qt-tasks.md) · [perf](modules/qt-perf.md) · [file-types](modules/qt-file-types.md) · [native-frame](modules/qt-native-frame.md) · [qasync-timer-fix](modules/qt-qasync-timer-fix.md) · [theme](modules/qt-theme.md) · [chat-panel-model](modules/qt-chat-panel-model.md) · [chat-state](modules/qt-chat-state.md) · [chat-worker](modules/chat-worker.md) · [chat-render](modules/chat-render.md) · [session-bus](modules/qt-session-bus.md) · [session-controller](modules/qt-session-controller.md) ·  [chat-controller](modules/qt-chat-controller.md) · [chat-items](modules/qt-chat-items.md) · [context-banner](modules/qt-context-banner.md) · [skill-controller](modules/qt-skill-controller.md) · [editor-controller](modules/qt-editor-controller.md) · [automation-controller](modules/qt-automation-controller.md) · [notification-controller](modules/qt-notification-controller.md) · [markdown](modules/qt-markdown.md) · [latex](modules/qt-latex.md) · [yaml-highlight](modules/qt-yaml-highlight.md) · [highlighter](modules/qt-highlighter.md) · [error-handler](modules/qt-error-handler.md) · [models](modules/qt-models.md) · [qt-roles](modules/qt-qt-roles.md) |

## Conventions used in this wiki

Each module page follows a fixed order:

1. **Purpose** — what the module/class is for.
2. **Deliverables** — what it produces (return values, files, events, UI).
3. **Steps / Flow** — ordered runtime steps.
4. **Function Reference** — per-function input/output tables.

Function reference tables use these columns:

| Column | Meaning |
|---|---|
| Signature | exact `def` line |
| Inputs | parameter name, type, meaning |
| Output | return type + semantics |
| Flow | step-by-step (non-trivial methods only) |
| Raises / Side effects | exceptions, mutations, emitted events |

Names follow the Qt toolkit: `QObject` controllers composed
by `ProcooQtUI`, `@Signal`/`@Slot` boundaries to QML, `_handle_*` handlers, the
`procoo_qt` logger, and QML views under `src/qml/`. Authoring conventions for the
Qt codebase live in [`../AGENTS.md`](../AGENTS.md).
