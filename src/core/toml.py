import tomllib
from pathlib import Path
from typing import Any

__all__ = ["load_toml"]


def load_toml(path: str | Path) -> dict[str, Any]:
    """Read and return a TOML document from ``path``."""
    with Path(path).open("rb") as config_file:
        return tomllib.load(config_file)
