from os import PathLike
from pathlib import Path

from src.commands.base import command
from src.decorators.logging import log_function, logger


def check_ls_invariant(path: Path) -> None:
    if not path.is_dir():
        raise NotADirectoryError(path)


@command(name="ls", aliases=("lookup",))
@log_function(logger=logger)
def ls(path: str | PathLike[str]) -> str:
    path = Path(path).resolve()
    check_ls_invariant(path)
    return "\n".join([entry.name for entry in path.iterdir()])
