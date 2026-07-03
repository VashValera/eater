"""
collector_worker.py
"""

import sys
import os
import traceback
import logging

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, "collector_process.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

sys.path.append(BASE_DIR)

from app.i18n import TEXTS, get_lang
from app.core.collector import run_single_group
from app.db.group_repository import GroupRepository
from app.services.telegram_service import TelegramService


def main():

    lang = get_lang()
    texts = TEXTS[lang]

    if len(sys.argv) < 5:
        print("Not enough arguments.")
        return

    group_name = sys.argv[1]
    account_name = sys.argv[2]
    api_id = int(sys.argv[3])
    api_hash = sys.argv[4]

    account_data = {
        "name": account_name,
        "api_id": api_id,
        "api_hash": api_hash
    }

    print(f"\n=== {texts['collector_title']}: {group_name} ===\n")

    try:

        group_repo = GroupRepository(group_name)
        added_count = 0

        with TelegramService(
            account_data["name"],
            account_data["api_id"],
            account_data["api_hash"]
        ) as client:

            for member in client.get_chat_members(group_name):

                user = member.user

                if user.is_bot:
                    continue

                group_repo.save_user(user)

                print(f"Added user: {user.username}")

                added_count += 1

        print(f"\nDone. Added: {added_count}")

    except Exception:
        traceback.print_exc()


if __name__ == "__main__":
    main()