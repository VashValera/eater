import os
import json
from rich.console import Console
from app.i18n import TEXTS, get_lang

console = Console()
SETTINGS_PATH = os.path.join("config", "settings.json")


def settings_menu():

    lang = get_lang()

    console.print("\n====== НАСТРОЙКИ ======", style="bold bright_white")
    console.print("[1] Русский", style="bright_cyan")
    console.print("[2] English", style="bright_cyan")
    console.print("[0] Назад", style="bright_cyan")

    choice = input(">>> ").strip()

    if choice == "0":
        return

    new_lang = "ru" if choice == "1" else "en"

    os.makedirs("config", exist_ok=True)

    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump({"language": new_lang}, f)

    console.print("Язык сохранён.", style="green")