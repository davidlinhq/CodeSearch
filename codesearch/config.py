from dataclasses import dataclass
from pathlib import Path
from typing import List

import json


DEFAULT_CONFIG_PATH = Path.home() / ".codesearch.json"


@dataclass
class Config:
    roots: List[Path]
    extensions: List[str]


def load_config(path: Path | None = None) -> Config | None:
    cfg_path = path or DEFAULT_CONFIG_PATH
    if not cfg_path.exists():
        return None

    try:
        data = json.loads(cfg_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None

    roots_raw = data.get("roots") or []
    exts_raw = data.get("extensions") or []

    roots = [Path(p).expanduser() for p in roots_raw]
    extensions = [e if e.startswith(".") else f".{e}" for e in exts_raw]

    return Config(roots=roots, extensions=extensions)

