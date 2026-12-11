
import logging

from pathlib import Path

from logging.handlers import RotatingFileHandler


# Project root directory

BASE_DIR = Path(__file__).resolve().parent.parent


# Log directory

LOG_DIR = BASE_DIR / "logs"


def setup_logger(
    name="student_career_analyzer",
    log_dir=LOG_DIR
):

    # Create logs directory

    log_dir = Path(log_dir)

    log_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    # Create logger

    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    logger.propagate = False

    # Prevent duplicate handlers

    if logger.handlers:
        return logger

    # Define log format

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | "
        "%(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # File handler

    file_handler = RotatingFileHandler(
        log_dir / "app.log",
        maxBytes=1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setLevel(logging.INFO)

    file_handler.setFormatter(formatter)

    # Console handler

    console_handler = logging.StreamHandler()

    console_handler.setLevel(logging.INFO)

    console_handler.setFormatter(formatter)

    # Add handlers to logger

    logger.addHandler(file_handler)

    logger.addHandler(console_handler)

    return logger
