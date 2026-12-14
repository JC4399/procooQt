"""Shared file-extension mapping for the editor tree label and highlighter language.

The file tree shows a short extension label per row and the editor picks a
highlighter language from the same suffix, so both read one table here instead of
maintaining two parallel maps.
"""

from __future__ import annotations

from pathlib import Path

#: Folder marker shown for directory rows.
FOLDER_ICON = "dir"

#: Fallback label for files whose extension is not in :data:`EXTENSION_MAP`.
FILE_ICON = "file"

#: Fallback language for files whose extension is not in :data:`EXTENSION_MAP`.
PLAIN_LANGUAGE = "plain"

#: Extension → ``(tree label, highlighter language or None for plain)``.
EXTENSION_MAP: dict[str, tuple[str, str | None]] = {
    ".py": ("py", "python"),
    ".pyi": ("py", "python"),
    ".md": ("md", "markdown"),
    ".json": ("json", "json"),
    ".yaml": ("yaml", "yaml"),
    ".yml": ("yaml", "yaml"),
    ".toml": ("toml", None),
    ".sh": ("sh", "bash"),
    ".bash": ("bash", "bash"),
    ".js": ("js", "javascript"),
    ".jsx": ("jsx", "javascript"),
    ".ts": ("ts", "javascript"),
    ".tsx": ("tsx", "javascript"),
    ".html": ("html", "html"),
    ".xml": ("xml", "html"),
    ".css": ("css", "css"),
    ".sql": ("sql", "sql"),
    ".java": ("java", None),
    ".rs": ("rs", None),
    ".go": ("go", None),
    ".cpp": ("cpp", None),
    ".c": ("c", None),
    ".h": ("h", None),
    ".hpp": ("hpp", None),
    ".cs": ("cs", None),
    ".swift": ("swift", None),
    ".kt": ("kt", None),
    ".rb": ("rb", None),
    ".php": ("php", None),
}


def icon_label(name: str) -> str:
    """Return the short extension label shown for a file row.

    Args:
        name: The file's display name.

    Returns:
        The mapped label, or :data:`FILE_ICON` for an unknown extension.
    """
    return EXTENSION_MAP.get(Path(name).suffix.lower(), (FILE_ICON, None))[0]


def detect_language(filepath: str) -> str:
    """Detect a highlighter language from a file path's suffix.

    Args:
        filepath: The file path to inspect.

    Returns:
        The language name, or :data:`PLAIN_LANGUAGE` when the extension is
        unknown or has no dedicated rule set.
    """
    language = EXTENSION_MAP.get(Path(filepath).suffix.lower(), (FILE_ICON, None))[1]
    return language or PLAIN_LANGUAGE
