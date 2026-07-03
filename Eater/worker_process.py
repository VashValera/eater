"""
worker_process.py
"""

import sys
import os
import traceback
import logging

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, "worker_process.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

sys.path.append(BASE_DIR)

from app.i18n import TEXTS, get_lang

try:
    from app.core.worker import run_single_worker
except Exception:
    print("Worker import error.")
    traceback.print_exc()
    input("Press Enter...")
    sys.exit(1)


def main():

    lang = get_lang()
    texts = TEXTS[lang]

    if len(sys.argv) < 9:
        logging.error("Not enough arguments.")
        return

    group_name = sys.argv[1]
    account_name = sys.argv[2]
    api_id = int(sys.argv[3])
    api_hash = sys.argv[4]
    limit = int(sys.argv[5])
    target_group = sys.argv[6]
    min_delay = int(sys.argv[7])
    max_delay = int(sys.argv[8])

    account_data = {
        "name": account_name,
        "api_id": api_id,
        "api_hash": api_hash
    }

    try:

        result = run_single_worker(
            group_name,
            account_data,
            limit,
            target_group,
            min_delay,
            max_delay
        )

        print(
            f"{texts['worker_finished']} "
            f"(processed={result['processed']}, remaining={result['remaining']})"
        )

    except KeyboardInterrupt:
        print("Interrupted.")
    except Exception:
        traceback.print_exc()


if __name__ == "__main__":
    main()