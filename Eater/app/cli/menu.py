"""
menu.py

Главное меню eater.
Использует i18n.
Стилизует [h] отдельно.
"""

from rich.console import Console
from rich.text import Text
from app.cli.banners import get_random_banner
from app.i18n import TEXTS, get_lang

console = Console()


def show_banner():
    """
    Показывает описание + случайный баннер.
    """
    lang = get_lang()
    console.print("\n" + TEXTS[lang]["description"], style="bright_white")
    console.print(get_random_banner())


def show_main_options():
    """
    Главное меню.
    Пункты — bright_magenta.
    Кнопка [h] — выделена отдельно.
    """

    lang = get_lang()

    # Основные пункты меню
    console.print("\n" + TEXTS[lang]["menu_accounts"], style="bright_magenta")
    console.print(TEXTS[lang]["menu_collector"], style="bright_magenta")
    console.print(TEXTS[lang]["menu_worker"], style="bright_magenta")
    console.print(TEXTS[lang]["menu_settings"], style="bright_magenta")
    console.print(TEXTS[lang]["menu_exit"], style="bright_magenta")

    help_line = Text()
    help_line.append("[", style="bright_magenta")
    help_line.append("h", style="bright_cyan bold")
    help_line.append("]", style="bright_magenta")
    help_line.append(" " + TEXTS[lang]["menu_help"], style="bright_magenta")

    console.print(help_line)