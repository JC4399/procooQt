"""JSON-backed persistence for notification history."""

from __future__ import annotations

import logging
from pathlib import Path

from ..util.json_store import read_json, write_json

logger = logging.getLogger("procoo_qt")


class NotificationStore:
    """Reads and writes the notification list as a single JSON file.

    Attributes:
        path: Path to ``notifications.json``.
    """

    def __init__(self, storage_dir: str) -> None:
        """Initialise the store.

        Args:
            storage_dir: Root storage directory; the file lives directly in it.
        """
        self.path = Path(storage_dir) / "notifications.json"

    # ------------------------------------------------------------------
    #  Public: CRUD
    # ------------------------------------------------------------------

    def load(self) -> list[dict]:
        """Load stored notification dicts.

        Returns:
            A list of raw notification dicts (empty when missing or corrupt).
        """
        if not self.path.is_file():
            return []
        try:
            data = read_json(self.path)
        except Exception as error:
            logger.error("Failed to read notifications: %s", error)
            return []
        items = data.get("notifications", []) if isinstance(data, dict) else []
        return items if isinstance(items, list) else []

    def save(self, notifications: list[dict]) -> None:
        """Atomically persist the full notification list.

        Args:
            notifications: Notification dicts, newest first.
        """
        try:
            write_json(self.path, {"notifications": notifications})
        except OSError as error:
            logger.error("Failed to write notifications: %s", error)
