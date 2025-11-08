from pathlib import Path

from src.commands.base import command
from src.decorators.logging import log_function, logger


def check_cat_invariant(path: Path) -> None:
    if not path.is_file():
        raise ValueError(f"{path} is not a file")


@command(name="cat", aliases=("display",))
@log_function(logger=logger)
def cat(filename: str, binary_mode: str | None = None) -> str | bytes:
    filename = Path(filename).resolve()
    check_cat_invariant(filename)
    if binary_mode == "binary":
        return filename.read_bytes()
    else:
        return filename.read_text(errors="ignore")
