"""
collector.py

Collector eater:
Sequential subprocess
Передаёт количество добавленных пользователей
"""

import sys
import os
import subprocess
from rich.console import Console
from app.db.account_repository import AccountRepository
from app.cli.ui import success, warning
from app.i18n import TEXTS, get_lang
from config.settings import BASE_DIR

console = Console()


# =========================================================
#  АВТОНОМНАЯ ЛОГИКА (НЕ ТРОГАЕМ)
# =========================================================

def run_single_group(group_name: str, account_data: dict):

    from app.db.group_repository import GroupRepository
    from app.services.telegram_service import TelegramService

    name = account_data["name"]
    api_id = account_data["api_id"]
    api_hash = account_data["api_hash"]

    group_repo = GroupRepository(group_name)
    added_count = 0

    with TelegramService(name, api_id, api_hash) as client:

        for member in client.get_chat_members(group_name):

            user = member.user

            if user.is_bot:
                continue

            group_repo.save_user(user)
            print(f"Добавлен пользователь: {user.username}")

            added_count += 1

    return added_count


# =========================================================
#  CLI ЛОГИКА
# =========================================================

def run_collector():

    lang = get_lang()

    console.print(
        f"\n================ {TEXTS[lang]['collector_title']} ================",
        style="bold bright_white"
    )

    console.print(TEXTS[lang]["collector_description"], style="bright_white")

    account_repo = AccountRepository()
    groups = []

    # Ввод групп
    while True:

        console.print(TEXTS[lang]["collector_enter_group"], style="bright_cyan")
        group = input(">>> ").strip()

        if group.lower() == "h":
            console.print(TEXTS[lang]["collector_help_text"], style="white")
            continue

        if group == "0":
            return

        group = group.replace("@", "")
        groups.append(group)

        if len(groups) >= 5:
            warning("Максимум 5 групп.")
            break

        console.print(TEXTS[lang]["collector_add_more"], style="bright_cyan")
        console.print("[1] Да")
        console.print("[2] Нет")
        console.print("[0] Назад")
        console.print("[h] " + TEXTS[lang]["menu_help"], style="bright_cyan")

        choice = input(">>> ").strip().lower()

        if choice == "h":
            console.print(TEXTS[lang]["collector_help_text"], style="white")
            continue

        if choice == "0":
            return

        if choice != "1":
            break

    if not groups:
        return

    accounts = account_repo.get_all()

    if not accounts:
        warning("Нет доступных аккаунтов.")
        return

    console.print(TEXTS[lang]["collector_select_account"], style="bright_cyan")

    for acc in accounts:
        console.print(f"- {acc[1]}", style="white")

    selected = None

    while True:

        console.print(TEXTS[lang]["collector_enter_account"], style="bright_cyan")
        name = input(">>> ").strip()

        if name.lower() == "h":
            console.print(TEXTS[lang]["collector_help_text"], style="white")
            continue

        if name == "0":
            return

        for acc in accounts:
            if acc[1] == name:
                selected = acc

        if not selected:
            warning("Аккаунт не найден.")
            continue

        if selected[5] != "active":
            warning("Аккаунт inactive.")
            return

        break

    console.print(TEXTS[lang]["collector_confirm"], style="bright_cyan")
    console.print(f"Группы: {', '.join(groups)}")
    console.print(f"Аккаунт: {selected[1]}")
    console.print("[1] Да")
    console.print("[2] Нет")
    console.print("[0] Назад")
    console.print("[h] " + TEXTS[lang]["menu_help"], style="bright_cyan")

    confirm = input(">>> ").strip().lower()

    if confirm != "1":
        return

    worker_path = os.path.join(BASE_DIR, "collector_worker.py")

    # Sequential запуск
    for group in groups:

        args = [
            sys.executable,
            worker_path,
            group,
            selected[1],
            str(selected[2]),
            selected[3]
        ]

        try:
            result = subprocess.run(
                args,
                capture_output=True,
                text=True,
                creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == "nt" else 0
            )

            added_count = 0

            for line in result.stdout.splitlines():
                if line.startswith("RESULT:"):
                    added_count = line.replace("RESULT:", "").strip()

            success(f"{group} завершена, добавлено {added_count} пользователей.")

        except Exception as e:
            warning(f"Ошибка запуска группы {group}: {e}")