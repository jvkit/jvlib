"""jv web WebBridge HTTP 客户端 — 纯 Python，无 curl 依赖."""

import json
import subprocess
from typing import Any
from urllib.request import Request, urlopen
from urllib.error import URLError

import typer

from jvlib.commands.web.session import get_session

_DAEMON_URL = "http://127.0.0.1:10086/command"


def _request(payload: dict, timeout: float = 30) -> dict:
    """发送 HTTP 请求到 WebBridge daemon（纯 Python urllib）."""
    from socket import timeout as SocketTimeout

    payload["session"] = get_session()
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = Request(
        _DAEMON_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except SocketTimeout:
        typer.echo("[ERR] 请求超时，WebBridge 响应过慢", err=True)
        raise typer.Exit(1)
    except URLError as e:
        typer.echo(f"[ERR] 连接 WebBridge 失败: {e}", err=True)
        raise typer.Exit(1)
    except json.JSONDecodeError as e:
        typer.echo(f"[ERR] JSON 解析失败: {e}", err=True)
        raise typer.Exit(1)


def check_status() -> dict:
    """检查 WebBridge 状态（通过 CLI 工具）."""
    import os
    bin_path = os.path.expanduser("~/.kimi-webbridge/bin/kimi-webbridge")
    result = subprocess.run(
        [bin_path, "status"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        return {"running": False, "error": result.stderr}
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"running": False, "error": result.stdout}


def navigate(url: str, new_tab: bool = False, group_title: str | None = None) -> dict:
    args = {"url": url, "newTab": new_tab}
    if group_title:
        args["group_title"] = group_title
    return _request({"action": "navigate", "args": args})


def find_tab(url: str, active: bool = False) -> dict:
    return _request({"action": "find_tab", "args": {"url": url, "active": active}})


def snapshot() -> dict:
    return _request({"action": "snapshot", "args": {}})


def click(selector: str) -> dict:
    return _request({"action": "click", "args": {"selector": selector}})


def fill(selector: str, value: str) -> dict:
    return _request({"action": "fill", "args": {"selector": selector, "value": value}})


def evaluate(code: str) -> dict:
    return _request({"action": "evaluate", "args": {"code": code}})


def screenshot(format_: str = "png", quality: int | None = None, selector: str | None = None) -> dict:
    args: dict[str, Any] = {"format": format_}
    if quality is not None:
        args["quality"] = quality
    if selector:
        args["selector"] = selector
    return _request({"action": "screenshot", "args": args}, timeout=15)


def save_pdf(paper_format: str = "a4", landscape: bool = False) -> dict:
    return _request({"action": "save_as_pdf", "args": {"paper_format": paper_format, "landscape": landscape}}, timeout=15)


def list_tabs() -> dict:
    return _request({"action": "list_tabs", "args": {}})


def close_tab() -> dict:
    return _request({"action": "close_tab", "args": {}})


def close_session() -> dict:
    return _request({"action": "close_session", "args": {}})
