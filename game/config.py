from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "tolerance": 5,
    "myth_deck": [],
    "ui": {"show_debug": False},
}

class Config:
    def __init__(self, data: Dict[str, Any]):
        merged = {"tolerance": DEFAULT_CONFIG["tolerance"],
                  "myth_deck": DEFAULT_CONFIG["myth_deck"],
                  "ui": {**DEFAULT_CONFIG["ui"]}}
        if data:
            if isinstance(data.get("tolerance"), (int, float, str)):
                try:
                    merged["tolerance"] = int(data["tolerance"])
                except Exception:
                    pass
            if isinstance(data.get("myth_deck"), list):
                merged["myth_deck"] = [
                    item for item in data["myth_deck"]
                    if isinstance(item, dict) and "name" in item and isinstance(item.get("effect"), dict)
                ]
            if isinstance(data.get("ui"), dict):
                merged["ui"].update(data["ui"])
        self.data = merged

    @property
    def tolerance(self) -> int:
        return int(self.data.get("tolerance", DEFAULT_CONFIG["tolerance"]))

    @property
    def myth_deck(self) -> list:
        return self.data.get("myth_deck", DEFAULT_CONFIG["myth_deck"]) or []

    @property
    def ui_debug(self) -> bool:
        return bool(self.data.get("ui", {}).get("show_debug", False))

def load_config(path: str = "config.json") -> Config:
    p = Path(path)
    if not p.exists():
        return Config(DEFAULT_CONFIG)
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
        return Config(raw)
    except Exception:
        return Config(DEFAULT_CONFIG)