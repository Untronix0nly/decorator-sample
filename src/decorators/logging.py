import logging
from functools import wraps
from logging import Logger

logger = logging.getLogger(__name__)


def log_function(logger: Logger):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f"{func.__name__}({args}, {kwargs})")
            try:
                return func(*args, **kwargs)
            except OSError as e:
                logger.error(f"{func.__name__}({args}, {kwargs})")
                raise

        return wrapper

    return decorator
