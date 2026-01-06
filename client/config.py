# ניהול נתיבים לפי Linux conventions

from pathlib import Path
import os
import platform

APP_NAME = "asset_client"


def _get_base_dirs():

    system = platform.system().lower()

    if system == "windows":
        local = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        roaming = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    else:
        # Linux / macOS
        local = Path.home() / ".local" / "share"
        roaming = Path.home() / ".config"

    cache = Path.home() / ".cache" if system != "windows" else local
    return local, roaming, cache


LOCAL_BASE, CONFIG_BASE, CACHE_BASE = _get_base_dirs()

DATA_DIR = LOCAL_BASE / APP_NAME
CONFIG_DIR = CONFIG_BASE / APP_NAME
CACHE_DIR = CACHE_BASE / APP_NAME


def ensure_directories() -> None:

    for directory in (DATA_DIR, CONFIG_DIR, CACHE_DIR):
        directory.mkdir(parents=True, exist_ok=True)
