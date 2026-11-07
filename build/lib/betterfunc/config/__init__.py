import json
import os
import tempfile
from importlib.resources import files
from pathlib import Path
from typing import Any

__all__ = ["get_config", "get_config_dir", "load_config", "save_config", "set_config"]


def get_config_dir() -> Path:
    if os.name == "nt":
        base_dir = os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming"
    elif sys_platform_is_macos():
        base_dir = Path.home() / "Library" / "Application Support"
    else:
        base_dir = os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config"
    return Path(base_dir) / "betterfunc"


def sys_platform_is_macos() -> bool:
    return os.sys.platform == "darwin"


def load_config() -> dict[str, Any]:
    with files(__package__).joinpath("default.json").open("r", encoding="utf-8") as file:
        config = json.load(file)
    if not isinstance(config, dict):
        raise ValueError("The packaged betterfunc configuration must be a JSON object")

    user_config_path = get_config_dir() / "config.json"
    if user_config_path.exists():
        with user_config_path.open("r", encoding="utf-8") as file:
            user_config = json.load(file)
        if not isinstance(user_config, dict):
            raise ValueError(f"User configuration must be a JSON object: {user_config_path}")
        config.update(user_config)
    return config


def save_config(config: dict[str, Any]) -> None:
    if not isinstance(config, dict):
        raise TypeError("config must be a dictionary")

    config_dir = get_config_dir()
    config_dir.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=config_dir,
            prefix=".config-",
            suffix=".tmp",
            delete=False,
        ) as file:
            temporary_path = Path(file.name)
            json.dump(config, file, ensure_ascii=False, indent=2)
            file.write("\n")
        temporary_path.replace(config_dir / "config.json")
    finally:
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()


def get_config(key: str, default: Any = None) -> Any:
    return load_config().get(key, default)


def set_config(key: str, value: Any) -> None:
    config = load_config()
    config[key] = value
    save_config(config)
