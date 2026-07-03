import logging
import sys


def handle_exception(e: Exception):

    logging.error(f"Unhandled exception: {str(e)}")

    print("\n❌ Произошла ошибка:")
    print(str(e))

    input("\nНажмите Enter для выхода...")

    sys.exit(1)