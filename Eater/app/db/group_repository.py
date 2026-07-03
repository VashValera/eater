"""
group_repository.py

Работа с таблицей users для конкретной группы.
Добавлена защита от зависших задач.
"""

import os
from datetime import datetime
from config.settings import DB_DIR
from app.db.database import get_connection


class GroupRepository:

    def __init__(self, group_name):

        os.makedirs(DB_DIR, exist_ok=True)

        self.db_path = os.path.join(DB_DIR, f"{group_name}.db")
        self.conn = get_connection(self.db_path)
        self._create_table()

    # -----------------------------------------------------

    def _create_table(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                last_name TEXT,
                is_bot INTEGER,
                created_at TEXT,
                processed INTEGER DEFAULT 0
            )
        """)

        self.conn.commit()

    # -----------------------------------------------------

    def save_user(self, user):

        cursor = self.conn.cursor()

        cursor.execute("SELECT id FROM users WHERE id=?", (user.id,))
        exists = cursor.fetchone()

        if exists:
            cursor.execute("""
                UPDATE users
                SET username=?, first_name=?, last_name=?, is_bot=?
                WHERE id=?
            """, (
                user.username,
                user.first_name,
                user.last_name,
                int(user.is_bot),
                user.id
            ))
        else:
            cursor.execute("""
                INSERT INTO users
                (id, username, first_name, last_name, is_bot, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                user.id,
                user.username,
                user.first_name,
                user.last_name,
                int(user.is_bot),
                datetime.utcnow().isoformat()
            ))

        self.conn.commit()

    # -----------------------------------------------------

    def get_unprocessed(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT id, username
            FROM users
            WHERE processed = 0
            LIMIT 1
        """)

        return cursor.fetchone()

    # -----------------------------------------------------

    def update_status(self, user_id, status):

        cursor = self.conn.cursor()

        cursor.execute("""
            UPDATE users
            SET processed=?
            WHERE id=?
        """, (status, user_id))

        self.conn.commit()

    # -----------------------------------------------------

    def count_unprocessed(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM users
            WHERE processed = 0
        """)

        result = cursor.fetchone()

        return result[0] if result else 0

    # -----------------------------------------------------
    #  НОВЫЙ МЕТОД
    # -----------------------------------------------------

    def reset_in_progress(self):
        """
        Сбрасывает зависшие записи:
        processed = 1 → processed = 0
        """

        cursor = self.conn.cursor()

        cursor.execute("""
            UPDATE users
            SET processed = 0
            WHERE processed = 1
        """)

        self.conn.commit()