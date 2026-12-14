"""Atomic JSON read/write helpers shared by the app's JSON stores."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def read_json(path: Path) -> Any:
    """Return the parsed JSON document at *path*.

    Args:
        path: The file to read.

    Returns:
        The parsed document.

    Raises:
        OSError: When the file cannot be opened.
        json.JSONDecodeError: When the file is not valid JSON.
    """
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, payload: Any) -> None:
    """Write *payload* to *path* as pretty JSON, atomically.

    The document is written to a sibling ``.tmp`` file and moved into place, so
    a concurrent reader never observes a partially written file.

    Args:
        path: The destination file.
        payload: Any JSON-serializable document; values that are not
            serializable fall back to ``str``.

    Raises:
        OSError: When the directory or file cannot be written.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.parent / (path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, default=str)
    tmp.replace(path)
