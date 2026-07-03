"""
telegram_client.py

Обёртка над Pyrogram.
"""

from pyrogram import Client


def create_client(session_name, api_id, api_hash):
    """
    Создаёт и возвращает Telegram Client.
    """
    return Client(session_name, api_id=api_id, api_hash=api_hash)