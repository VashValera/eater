"""
main.py

Главная точка входа eater.
Полная версия с:
- двуязычностью
- кнопкой [h]
- защитой от падений
- настройками языка
"""

import traceback
from rich.console import Console

from app.cli.menu import show_banner, show_main_options
from app.cli.settings_menu import settings_menu
from app.db.account_repository import AccountRepository
from app.core.collector import run_collector
from app.core.worker import run_worker
from app.i18n import TEXTS, get_lang

console = Console()


# =========================================================
#  ACCOUNTS MENU
# =========================================================

def accounts_menu():

    repo = AccountRepository()

    while True:

        lang = get_lang()

        console.print("\n====== ACCOUNTS ======", style="bold bright_white")
        console.print(TEXTS[lang]["acc_list"], style="bright_cyan")
        console.print(TEXTS[lang]["acc_info"], style="bright_cyan")
        console.print(TEXTS[lang]["acc_add"], style="bright_cyan")
        console.print(TEXTS[lang]["acc_delete"], style="bright_cyan")
        console.print(TEXTS[lang]["acc_back"], style="bright_cyan")
        console.print("[h] " + TEXTS[lang]["menu_help"], style="bright_cyan")

        choice = input(">>> ").strip().lower()

        if choice == "h":
            console.print(TEXTS[lang]["help_text"], style="white")
            continue

        if choice == "0":
            return

        try:

            if choice == "1":
                accounts = repo.masked_view()
                if not accounts:
                    console.print(TEXTS[lang]["no_accounts"], style="yellow")
                    continue

                for acc in accounts:
                    console.print(f"{acc[0]}, '{acc[1]}'")

            elif choice == "2":
                name = input(TEXTS[lang]["enter_account"]).strip()
                if name == "0":
                    continue

                accounts = repo.masked_view()
                selected = next((a for a in accounts if a[1] == name), None)

                if not selected:
                    console.print(TEXTS[lang]["not_found"], style="red")
                    continue

                console.print("\n====== INFO ======", style="bold bright_white")
                console.print(f"ID: {selected[0]}")
                console.print(f"Name: {selected[1]}")
                console.print(f"API ID: {selected[2]}")
                console.print(f"API HASH: {selected[3]}")
                console.print(f"Status: {selected[4]}")
                console.print(f"Created: {selected[5]}")

            elif choice == "3":
                name = input(TEXTS[lang]["enter_account"]).strip()
                if name == "0":
                    continue

                api_id = input("API ID: ").strip()
                api_hash = input("API HASH: ").strip()

                repo.add(name, int(api_id), api_hash)
                console.print(TEXTS[lang]["account_added"], style="green")

            elif choice == "4":
                name = input(TEXTS[lang]["enter_account"]).strip()
                if name == "0":
                    continue

                repo.delete(name)
                console.print(TEXTS[lang]["account_deleted"], style="green")

            else:
                console.print(TEXTS[lang]["invalid_choice"], style="red")

        except Exception:
            traceback.print_exc()
            input("\nPress Enter...")


# =========================================================
#  MAIN LOOP
# =========================================================

def main():

    show_banner()

    while True:

        show_main_options()

        choice = input(">>> ").strip().lower()
        lang = get_lang()

        if choice == "h":
            console.print(TEXTS[lang]["help_text"], style="white")
            continue

        try:

            if choice == "1":
                accounts_menu()

            elif choice == "2":
                run_collector()

            elif choice == "3":
                run_worker()

            elif choice == "4":
                settings_menu()

            elif choice == "5":
                console.print(TEXTS[lang]["exit"], style="white")
                break

            else:
                console.print(TEXTS[lang]["invalid_choice"], style="red")

        except Exception:
            traceback.print_exc()
            input("\nPress Enter...")


if __name__ == "__main__":
    main()