import logging

from src.commands.base import CallableCommand
from src.common.settings import LOGGING_CONFIG
from src.decorators.logging import logger
from src.exceptions.invariants import InvariantErrorException
from src.router.dict_router import DictRouter


logging.config.dictConfig(LOGGING_CONFIG)


def init_router(routes: dict[str, CallableCommand] = None) -> DictRouter:
    return DictRouter(logger=logger, routes=routes)


def read_input():
    return input("Введите пожалуйста команду для крутки: ").lower()


def parsing_input(user_input: str) -> tuple[str, list[str], list[str]]:
    payload = user_input.split(" ")
    command, *payload = payload
    arguments: list[str] = []
    flags: list[str] = []
    for item in payload:
        if item.startswith("-"):
            flags.append(item)
        else:
            arguments.append(item)
    return command, arguments, flags


def main() -> None:
    router = init_router()
    try:
        while (cin := read_input()) != "exit":
            command, paths, flags = parsing_input(cin)
            function = router.route(command)
            try:
                print(function(*paths, *flags))
            except InvariantErrorException as e:
                print(e)
            except OSError as e:
                print(e)
    except KeyboardInterrupt:
        print("Юзверь меня уничтожил")


if __name__ == "__main__":
    main()
