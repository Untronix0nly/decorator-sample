import os
from os import PathLike
from pathlib import Path

from src.exceptions.invariants import InvariantFileNotFoundError, InvariantPermissionError


def check_validity(paths: list[str | PathLike[str]]) -> list[str | PathLike[str]] | None:
    for path in paths:
        current_path = Path(path)
        if not current_path.exists():
            raise InvariantFileNotFoundError(f"Path {path} does not exist")
        if not os.access(current_path, os.R_OK):
            raise InvariantPermissionError(f"You have no access to {path}")
    return paths




