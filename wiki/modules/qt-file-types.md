# qt.file_types — extension mapping

Source: `src/qt/file_types.py`

## Purpose

The file tree shows a short extension label per row and the editor picks a
highlighter language from the same suffix. Both read one table here instead of
maintaining two parallel maps in [`FileTreeModel`](qt-models.md) and
[`EditorController`](qt-editor-controller.md).

## Deliverables

- `EXTENSION_MAP` — extension → `(tree label, highlighter language or None)`.
- `FOLDER_ICON` / `FILE_ICON` / `PLAIN_LANGUAGE` — the fallbacks.
- `icon_label(name)` — the tree label for a file name.
- `detect_language(filepath)` — the highlighter language for a path.

## Steps / Flow

1. `FileTreeModel._file_row` calls `icon_label(name)` for `FileRole.ICON`.
2. `EditorController` calls `detect_language(filepath)` when a file is opened and
   passes the result to `CodeHighlighter.set_language`.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `def icon_label(name: str) -> str` | file display name | mapped label or `FILE_ICON` | `Path(name).suffix.lower()` lookup | — |
| `def detect_language(filepath: str) -> str` | file path | language name or `PLAIN_LANGUAGE` | same lookup; `None` means plain | — |
