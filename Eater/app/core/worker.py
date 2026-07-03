"""
worker.py
"""

import os
import random
import time
import subprocess
import sys

from invait import process_user
from app.db.group_repository import GroupRepository
from app.db.account_repository import AccountRepository
from app.cli.ui import success, warning
from rich.console import Console
from app.i18n import TEXTS, get_lang
from config.settings import (
    BASE_DIR,
    DB_DIR,
    ROW_LIMIT,
    MIN_DELAY_MINUTES,
    MAX_DELAY_MINUTES,
    BIG_PAUSE_MIN_ROWS,
    BIG_PAUSE_MAX_ROWS,
    BIG_PAUSE_MIN_MINUTES,
    BIG_PAUSE_MAX_MINUTES
)

console = Console()


# =========================================================
# CORE
# =========================================================

def run_single_worker(group_name, account_data, limit,
                      target_group, min_delay, max_delay):

    from pyrogram import Client

    repo = GroupRepository(group_name)
    repo.reset_in_progress()

    processed_count = 0
    batch_counter = 0
    effective_limit = min(limit, ROW_LIMIT)

    next_big_pause_threshold = random.randint(
        BIG_PAUSE_MIN_ROWS,
        BIG_PAUSE_MAX_ROWS
    )

    console.print(f"\nLimit: {effective_limit}")

    with Client(
        account_data["name"],
        api_id=account_data["api_id"],
        api_hash=account_data["api_hash"]
    ) as app:

        console.print("✅ Connected to Telegram\n")

        while processed_count < effective_limit:

            row = repo.get_unprocessed()

            if not row:
                console.print("No more users.")
                break

            user_id, username = row

            try:
                repo.update_status(user_id, 1)

                console.print(f"➡ Processing: {username}")

                process_user(app, target_group, username)

                repo.update_status(user_id, 2)

                processed_count += 1
                batch_counter += 1

                if batch_counter >= next_big_pause_threshold:

                    big_pause_minutes = random.randint(
                        BIG_PAUSE_MIN_MINUTES,
                        BIG_PAUSE_MAX_MINUTES
                    )

                    console.print(
                        f"\n=== BIG PAUSE {big_pause_minutes} minutes ===\n"
                    )

                    time.sleep(big_pause_minutes * 60)

                    batch_counter = 0
                    next_big_pause_threshold = random.randint(
                        BIG_PAUSE_MIN_ROWS,
                        BIG_PAUSE_MAX_ROWS
                    )

                else:
                    delay_minutes = random.randint(min_delay, max_delay)
                    console.print(f"⏳ Delay {delay_minutes} minutes...\n")
                    time.sleep(delay_minutes * 60)

            except Exception as e:
                console.print(f"❌ Error: {e}")
                repo.update_status(user_id, 2)
                processed_count += 1

    remaining = repo.count_unprocessed()

    return {
        "processed": processed_count,
        "remaining": remaining
    }


# =========================================================
# CLI
# =========================================================

def run_worker():

    lang = get_lang()
    texts = TEXTS[lang]

    console.print(
        f"\n================ {texts['worker_title']} =================",
        style="bold bright_white"
    )

    console.print(
        texts["worker_description"],
        style="bright_white"
    )

    db_files = [
        f.replace(".db", "")
        for f in os.listdir(DB_DIR)
        if f.endswith(".db") and f != "accounts.db"
    ]

    if not db_files:
        warning("No databases found." if lang == "en" else "Нет баз данных.")
        return

    console.print(
        f"\n{texts['worker_available_db']}",
        style="bright_cyan"
    )

    for db in db_files:
        console.print(f"- {db}")

    console.print(
        f"\n{texts['worker_enter_db']}",
        style="bright_cyan"
    )

    group = input(">>> ").strip()

    if group == "0":
        return

    console.print(
        f"\n{texts['worker_target_group']}",
        style="bright_cyan"
    )

    target_group = input(">>> ").strip()

    if target_group == "0":
        return

    account_repo = AccountRepository()
    accounts = account_repo.get_all()

    if not accounts:
        warning("No accounts." if lang == "en" else "Нет аккаунтов.")
        return

    console.print(
        f"\n{texts['worker_available_accounts']}",
        style="bright_cyan"
    )

    for acc in accounts:
        console.print(f"- {acc[1]}")

    console.print(
        f"\n{texts['worker_enter_account']}",
        style="bright_cyan"
    )

    name = input(">>> ").strip()

    if name == "0":
        return

    selected = next((a for a in accounts if a[1] == name), None)

    if not selected:
        warning("Account not found." if lang == "en" else "Аккаунт не найден.")
        return

    account_data = {
        "name": selected[1],
        "api_id": selected[2],
        "api_hash": selected[3]
    }

    console.print(
        f"\n{texts['worker_enter_limit']}",
        style="bright_cyan"
    )

    limit_input = input(">>> ").strip()

    if limit_input == "0":
        return

    limit = int(limit_input)

    worker_path = os.path.join(BASE_DIR, "worker_process.py")

    args = [
        sys.executable,
        worker_path,
        group,
        account_data["name"],
        str(account_data["api_id"]),
        account_data["api_hash"],
        str(limit),
        target_group,
        str(MIN_DELAY_MINUTES),
        str(MAX_DELAY_MINUTES)
    ]

    if os.name == "nt":
        subprocess.run(args, creationflags=subprocess.CREATE_NEW_CONSOLE)
    else:
        subprocess.run(args)

    success(texts["worker_finished"])