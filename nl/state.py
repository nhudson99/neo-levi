"""Simple shared state for shell features (e.g., auto mode)."""

_auto_mode_enabled: bool = False
_active_task_id: str = None


def is_auto_mode() -> bool:
    return _auto_mode_enabled


def toggle_auto_mode() -> bool:
    global _auto_mode_enabled
    _auto_mode_enabled = not _auto_mode_enabled
    return _auto_mode_enabled


def set_auto_mode(enabled: bool) -> None:
    global _auto_mode_enabled
    _auto_mode_enabled = bool(enabled)


def get_active_task_id() -> str:
    """Get the currently active task ID, or None if no active task."""
    return _active_task_id


def set_active_task_id(task_id: str) -> None:
    """Set the active task ID."""
    global _active_task_id
    _active_task_id = task_id


def clear_active_task() -> None:
    """Clear the active task."""
    global _active_task_id
    _active_task_id = None
