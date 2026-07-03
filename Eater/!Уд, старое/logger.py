import logging
import os
from config import LOG_DIR, DEBUG_MODE


def setup_logger():

    os.makedirs(LOG_DIR, exist_ok=True)

    log_path = os.path.join(LOG_DIR, "app.log")

    logging.basicConfig(
        filename=log_path,
        level=logging.DEBUG if DEBUG_MODE else logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    if DEBUG_MODE:
        print("[DEBUG] Logger initialized")

    logging.info("Logger started")