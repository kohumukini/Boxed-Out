import logging
import logging.config

BASIC_FORMAT = "%(asctime)s %(levelname)s - %(message)s"
DETAILED_FORMAT = "%(asctime)s %(levelname)s %(filename)s:%(lineno)d %(message)s"

LOGGER_NAME = "boxed_out"


class MaxLevelFilter(logging.Filter):
    """Pass only records strictly below the given level."""

    def __init__(self, max_level: int) -> None:
        super().__init__()
        self.max_level = max_level

    def filter(self, record: logging.LogRecord) -> bool:
        return record.levelno < self.max_level


def build_logging_config(level: str = "INFO") -> dict[str, object]:
    """Build the dictConfig: basic format below WARNING, detailed format at WARNING and above."""
    return {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "basic": {"format": BASIC_FORMAT},
            "detailed": {"format": DETAILED_FORMAT},
        },
        "filters": {
            "below_warning": {
                "()": MaxLevelFilter,
                "max_level": logging.WARNING,
            },
        },
        "handlers": {
            "basic_console": {
                "class": "logging.StreamHandler",
                "level": "DEBUG",
                "formatter": "basic",
                "filters": ["below_warning"],
                "stream": "ext://sys.stdout",
            },
            "detailed_console": {
                "class": "logging.StreamHandler",
                "level": "WARNING",
                "formatter": "detailed",
                "stream": "ext://sys.stderr",
            },
        },
        "loggers": {
            LOGGER_NAME: {
                "level": level,
                "handlers": ["basic_console", "detailed_console"],
                "propagate": False,
            },
        },
    }


def configure_logging(level: str = "INFO") -> None:
    """Apply the logging configuration. Call once at application startup."""
    logging.config.dictConfig(build_logging_config(level))


def get_logger(name: str | None = None) -> logging.Logger:
    """Return the app logger, or a child logger (e.g. `get_logger(__name__)`)."""
    if name is None or name == LOGGER_NAME:
        return logging.getLogger(LOGGER_NAME)
    return logging.getLogger(f"{LOGGER_NAME}.{name}")
