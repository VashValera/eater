"""
account_repository.py

Работа с аккаунтами.
Автоматически добавляет колонку status,
если она отсутствует.
"""

import os
from datetime import datetime
from config.settings import DB_DIR
from app.db.database import get_connection


class AccountRepository:

    def __init__(self):
        os.makedirs(DB_DIR, exist_ok=True)
        self.db_path = os.path.join(DB_DIR, "accounts.db")
        self.conn = get_connection(self.db_path)
        self._create_table()
        self._migrate_table()  # <-- добавили авто-миграцию

    # --------------------------------------------------

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE,
                api_id INTEGER,
                api_hash TEXT,
                created_at TEXT
            )
        """)
        self.conn.commit()

    # --------------------------------------------------

    def _migrate_table(self):
        """
        Проверяет наличие колонки status.
        Если её нет — добавляет.
        """

        cursor = self.conn.cursor()

        cursor.execute("PRAGMA table_info(accounts)")
        columns = [col[1] for col in cursor.fetchall()]

        if "status" not in columns:
            cursor.execute(
                "ALTER TABLE accounts ADD COLUMN status TEXT DEFAULT 'active'"
            )
            self.conn.commit()

    # --------------------------------------------------

    def get_all(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM accounts")
        return cursor.fetchall()

    # --------------------------------------------------

    def get_active(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM accounts WHERE status='active'")
        return cursor.fetchall()

    # --------------------------------------------------

    def add(self, name, api_id, api_hash):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO accounts
            (name, api_id, api_hash, created_at, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            name,
            api_id,
            api_hash,
            datetime.utcnow().isoformat(),
            "active"
        ))
        self.conn.commit()

    # --------------------------------------------------

    def delete(self, name):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM accounts WHERE name=?", (name,))
        self.conn.commit()

    # --------------------------------------------------

    def set_status(self, name, status):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE accounts SET status=? WHERE name=?", (status, name))
        self.conn.commit()

    # --------------------------------------------------

    def masked_view(self):
        """
        Возвращает безопасный вывод аккаунтов.
        Работает независимо от структуры (5 или 6 колонок).
        """

        accounts = self.get_all()
        result = []

        for acc in accounts:

            # Если 6 колонок
            if len(acc) == 6:
                acc_id, name, api_id, api_hash, created_at, status = acc

            # Если 5 колонок (старый формат)
            elif len(acc) == 5:
                acc_id, name, api_id, api_hash, created_at = acc
                status = "active"

            else:
                continue

            masked_id = f"***{str(api_id)[-2:]}" if api_id else "***"
            masked_hash = f"{api_hash[:4]}***" if api_hash else "***"

            result.append((
                acc_id,
                name,
                masked_id,
                masked_hash,
                status,
                created_at
            ))

        return result