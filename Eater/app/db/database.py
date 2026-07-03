import sqlite3


def get_connection(db_path: str):
    """
    Централизованное подключение к SQLite.
    Позволяет позже заменить БД без изменения бизнес-логики.
    """
    return sqlite3.connect(db_path, timeout=10)