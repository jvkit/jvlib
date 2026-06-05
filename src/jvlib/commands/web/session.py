"""jv web session 管理."""

from pathlib import Path

_STATE_FILE = Path.home() / ".jv" / "web_session"


def _ensure_dir() -> None:
    _STATE_FILE.parent.mkdir(parents=True, exist_ok=True)


def get_session() -> str:
    """获取当前 session 名称（默认 jv-web）."""
    _ensure_dir()
    if _STATE_FILE.exists():
        text = _STATE_FILE.read_text(encoding="utf-8").strip()
        if text:
            return text
    return "jv-web"


def set_session(name: str) -> None:
    """设置当前 session 名称."""
    _ensure_dir()
    _STATE_FILE.write_text(name, encoding="utf-8")


def clear_session() -> None:
    """清除 session 状态."""
    if _STATE_FILE.exists():
        _STATE_FILE.unlink()
