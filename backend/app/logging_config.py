import logging

from app.config import settings


def configure_logging():

    logging.basicConfig(
        level=settings.LOG_LEVEL.upper(),
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S"
    )


def get_logger(name: str):

    return logging.getLogger(name)