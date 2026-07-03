from pyrogram import Client


class TelegramService:

    def __init__(self, session_name, api_id, api_hash):
        self.client = Client(session_name, api_id=api_id, api_hash=api_hash)

    def __enter__(self):
        self.client.start()
        return self.client

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.client.stop()