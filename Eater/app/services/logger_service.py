import logging
import os
from config.settings import LOG_DIR, DEBUG

os.makedirs(LOG_DIR, exist_ok=True)

def setup_logger(name: str, filename: str):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG if DEBUG else logging.INFO)

    file_handler = logging.FileHandler(os.path.join(LOG_DIR, filename))
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger