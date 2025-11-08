from logging import Logger
from typing import Callable

from src.commands.base import COMMANDS
from src.router.base import Router


class DictRouter(Router):
    def __init__(
        self,
        logger: Logger,
        routes: dict[str, Callable[[list[str], list[str]], str]] = None,
    ):
        logger.info(f"Initializing DictRouter with {routes or COMMANDS}")
        self._logger = logger
        self._routes = routes or COMMANDS

    def route(self, request: str) -> Callable[[list[str], list[str]], str]:
        try:
            return self._routes[request]
        except KeyError:
            self._logger.exception(f"{request} not found")
            raise
