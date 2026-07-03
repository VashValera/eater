"""
ui.py

Обёртка для красивого вывода через rich.
"""

from rich.console import Console
from rich.table import Table
from rich.prompt import Confirm

console = Console()

def clear():
    console.clear()

def success(msg):
    console.print(f"✅ {msg}", style="bold green")

def error(msg):
    console.print(f"❌ {msg}", style="bold red")

def warning(msg):
    console.print(f"⚠ {msg}", style="yellow")

def info(msg):
    console.print(f"ℹ {msg}", style="cyan")

def wait():
    input("\nНажмите Enter для продолжения...")

def confirm(msg):
    return Confirm.ask(msg)