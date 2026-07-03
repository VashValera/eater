"""
error_handler.py

Централизованный обработчик ошибок.
"""

from app.cli.ui import error

class AppError(Exception):
    pass

class UserError(AppError):
    pass

class SystemAppError(AppError):
    pass

def handle_error(e: Exception):
    if isinstance(e, UserError):
        error(str(e))
    else:
        error("Системная ошибка. Подробности в логах.")