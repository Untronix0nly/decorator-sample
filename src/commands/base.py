from functools import wraps
from typing import Callable, Any

COMMANDS = {}


# Ввожу синоним для типа, чтобы не дублировать
type CallableCommand = Callable[..., Any]


def command(
    name: str | None = None,
    *,
    aliases: tuple[str, ...] | None = None,
) -> Callable[[CallableCommand], CallableCommand]:
    """
    Декоратор для регистрации команды
    :param name: имя команды
    :param aliases: синоним для вызова команд
    :param help: строка помощи
    :return: обертка над функцией
    Пример:
        @command(alias="read")
        def cat(file_path: str | PathLike[str], binary: bool = False):
            ...
    """

    def decorator(func: CallableCommand) -> CallableCommand:
        command_name = (name or func.__name__).lower()
        if not command_name in COMMANDS:
            COMMANDS[command_name] = func

        for alias in aliases:
            if alias in COMMANDS:
                raise ValueError(f"Алиас {alias} занят")
            COMMANDS[alias] = func
        return func

    return decorator
