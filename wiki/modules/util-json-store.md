# util.json_store — atomic JSON helpers

Source: `src/util/json_store.py`

## Purpose

The app's JSON stores ([chat store](chat-store.md),
[notification store](notification.md), [automation state](automation-manager.md),
[presets](skill-preset.md), and sub-agent logs) all wrote a sibling `.tmp` file
and moved it into place, and all read with a tolerant fallback. These two
helpers own that so every store writes atomically and reads the same way.

## Deliverables

- `read_json(path)` — parse a JSON document.
- `write_json(path, payload)` — pretty-print a document atomically (temp file +
  `replace`), creating the parent directory when needed.

## Steps / Flow

1. A store calls `write_json(path, payload)`; the document is dumped to
   `path.name + ".tmp"` and moved over `path`, so a concurrent reader never sees
   a partially written file.
2. A store calls `read_json(path)` inside its own existence check and
   `try/except`, so a missing or corrupt file still falls back to its own
   default.

## Function Reference

| Signature | Inputs | Output | Flow | Raises / Side effects |
|---|---|---|---|---|
| `def read_json(path: Path) -> Any` | file to read | the parsed document | `json.load` | `OSError`, `json.JSONDecodeError` |
| `def write_json(path: Path, payload: Any) -> None` | destination file, document | `None` | `mkdir(parents=True)`, dump to `.tmp`, `replace` | `OSError`; non-serialisable values fall back to `str` |
