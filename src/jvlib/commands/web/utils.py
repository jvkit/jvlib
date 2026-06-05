"""jv web 工具函数."""

import base64
import json
from pathlib import Path


def decode_base64_to_file(data: str, path: Path) -> Path:
    """解码 base64 数据并写入文件."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(base64.b64decode(data))
    return path


def fmt_json(data: dict) -> str:
    """紧凑 JSON 字符串（避免换行膨胀）."""
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def pick_output_path(suggested: Path | None, suffix: str, default_name: str = "webbridge") -> Path:
    """确定输出文件路径."""
    if suggested:
        return suggested
    # 默认保存到桌面
    desktop = Path.home() / "Desktop"
    ts = __import__("time").time()
    name = f"{default_name}_{int(ts)}.{suffix}"
    return desktop / name
