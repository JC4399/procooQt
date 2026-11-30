# File drop flow

How a dropped local file becomes plain text in a target chat panel's input box.

Related: [`qt-chat-controller`](../modules/qt-chat-controller.md), [`qt-ui`](../modules/qt-ui.md), [`agent-turn-flow`](agent-turn-flow.md).

## Purpose

`ChatPanel.qml` owns the draft text for each split panel. A `DropArea` covering
the panel accepts OS file drags (`text/uri-list`) and appends quoted absolute
paths to that panel's `TextArea`. The normal send path then treats the paths like
any other user text, so no attachment model is introduced.

## Sequence

```
OS file drag over a ChatPanel
  │
DropArea.onEntered
  │  accept only text/uri-list drags with URLs and an enabled input
  │  set fileDropActive → input border uses Theme.colors.inputFocusedBorder
  ▼
DropArea.onDropped(drop)
  │  chat._format_file_drop(drop.urls)
  │    QUrl.isLocalFile → QUrl.toLocalFile → Path.resolve → quoted path
  │    non-local URLs are skipped
  ▼
ChatPanel.appendToInput(formatted)
  │  add a space if existing text does not end in whitespace
  │  insert at end → move caret to end → focus input
  ▼
ChatPanel.submit → chat._handle_send_for(chat_id, text)
```

## Notes

- The drop target is the `ChatPanel` under the cursor, so split workspaces can
  receive a file in any visible pane.
- Multiple files are returned in dropped order and joined with spaces, each as a
  quoted absolute path such as `"C:\\repo\\README.md"`.
- Drops are rejected while the panel is busy, because its input is disabled.
- `ChatController._format_file_drop` is a pure formatter; it does not touch chat
  state or send a message.
