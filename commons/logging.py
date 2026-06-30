from __future__ import annotations

from loguru import logger


def get_structured_logger(name: str, service: str):
    return logger.bind(module=name, service=service)


def setup_logging(*args, **kwargs) -> None:
    _ = args, kwargs


def setup_error_tracking(*args, **kwargs) -> None:
    _ = args, kwargs
