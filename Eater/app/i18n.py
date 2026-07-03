import os
import json

SETTINGS_PATH = os.path.join("config", "settings.json")


def get_lang():
    if not os.path.exists(SETTINGS_PATH):
        return "ru"
    with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
        return json.load(f).get("language", "ru")


TEXTS = {

    # =====================================================
    # 🇷🇺 RUSSIAN
    # =====================================================

    "ru": {

        # ============================
        # ОБЩЕЕ
        # ============================

        "description": (
            "EATER — инструмент автоматизации Telegram.\n\n"
            "Приложение предназначено для сбора пользователей из открытых Telegram‑групп "
            "и комментариев каналов в локальную базу данных SQLite. "
            "Система позволяет обрабатывать сохранённых пользователей "
            "и отправлять приглашения.\n\n"
            "⚠ Использование в целях спама может привести к блокировке аккаунта."
        ),

        "menu_accounts": "[1] Аккаунты",
        "menu_collector": "[2] Collector",
        "menu_worker": "[3] Worker",
        "menu_settings": "[4] Настройки",
        "menu_exit": "[5] Выход",
        "menu_help": "Помощь",

        "invalid_choice": "Неверный выбор.",
        "exit": "Выход.",

        # ============================
        # ПОМОЩЬ
        # ============================

        "help_title": "СПРАВКА",
        "help_text": (
            "Collector — сбор пользователей.\n"
            "Worker — обработка пользователей и инвайт.\n"
            "Аккаунты — управление аккаунтами.\n"
            "Настройки — смена языка.\n\n"
            "0 — возврат назад.\n"
        ),

        # ============================
        # COLLECTOR
        # ============================

        "collector_title": "Собрать данные (создать БД)",
        "collector_description": (
            "Сбор пользователей из открытых Telegram-групп.\n"
            "Пользователи сохраняются в отдельную базу данных.\n"
            "Боты автоматически исключаются."
        ),
        "collector_enter_group": "Введите группу (0 — назад):",
        "collector_add_more": "Добавить ещё группу?",
        "collector_select_account": "Выберите аккаунт:",
        "collector_enter_account": "Введите имя аккаунта (0 — назад):",
        "collector_confirm": "Подтвердить запуск Collector?",

        # ============================
        # ACCOUNTS
        # ============================

        "acc_list": "[1] Показать аккаунты",
        "acc_info": "[2] Информация об аккаунте",
        "acc_add": "[3] Добавить аккаунт",
        "acc_delete": "[4] Удалить аккаунт",
        "acc_back": "[0] Назад",
        "enter_account": "Введите имя аккаунта: ",
        "account_added": "Аккаунт добавлен.",
        "account_deleted": "Аккаунт удалён.",
        "not_found": "Аккаунт не найден.",
        "no_accounts": "Нет аккаунтов.",

        # ============================
        # WORKER
        # ============================

        "worker_title": "Worker",
        "worker_description": (
            "Обработка сохранённых пользователей "
            "и отправка приглашений в выбранную группу."
        ),
        "worker_available_db": "Доступные базы данных:",
        "worker_enter_db": "Введите имя базы (0 — назад):",
        "worker_target_group": "Введите группу, КУДА добавлять пользователей (без @):",
        "worker_available_accounts": "Доступные аккаунты:",
        "worker_enter_account": "Введите имя аккаунта (0 — назад):",
        "worker_enter_limit": "Введите лимит (0 — назад):",
        "worker_finished": "Worker завершён.",
        "worker_no_db": "Нет доступных баз данных.",
        "worker_no_accounts": "Нет доступных аккаунтов.",
        "worker_account_not_found": "Аккаунт не найден."
    },

    # =====================================================
    # 🇺🇸 ENGLISH
    # =====================================================

    "en": {

        # ============================
        # GENERAL
        # ============================

        "description": (
            "EATER is a Telegram automation tool.\n\n"
            "The application collects users from public Telegram groups "
            "into a local SQLite database and allows processing them "
            "and sending invitations.\n\n"
            "⚠ Abuse may result in account bans."
        ),

        "menu_accounts": "[1] Accounts",
        "menu_collector": "[2] Collector",
        "menu_worker": "[3] Worker",
        "menu_settings": "[4] Settings",
        "menu_exit": "[5] Exit",
        "menu_help": "Help",

        "invalid_choice": "Invalid choice.",
        "exit": "Exit.",

        # ============================
        # HELP
        # ============================

        "help_title": "HELP",
        "help_text": (
            "Collector — collect users.\n"
            "Worker — process users and send invites.\n"
            "Accounts — manage accounts.\n"
            "Settings — change language.\n\n"
            "0 — go back.\n"
        ),

        # ============================
        # COLLECTOR
        # ============================

        "collector_title": "Collect Data (Create DB)",
        "collector_description": (
            "Collect users from public Telegram groups.\n"
            "Users are stored in separate databases.\n"
            "Bots are excluded automatically."
        ),
        "collector_enter_group": "Enter group (0 — back):",
        "collector_add_more": "Add another group?",
        "collector_select_account": "Select account:",
        "collector_enter_account": "Enter account name (0 — back):",
        "collector_confirm": "Confirm Collector launch?",

        # ============================
        # ACCOUNTS
        # ============================

        "acc_list": "[1] Show accounts",
        "acc_info": "[2] Account info",
        "acc_add": "[3] Add account",
        "acc_delete": "[4] Delete account",
        "acc_back": "[0] Back",
        "enter_account": "Enter account name: ",
        "account_added": "Account added.",
        "account_deleted": "Account deleted.",
        "not_found": "Account not found.",
        "no_accounts": "No accounts.",

        # ============================
        # WORKER
        # ============================

        "worker_title": "Worker",
        "worker_description": (
            "Process stored users "
            "and send invitations to the selected group."
        ),
        "worker_available_db": "Available group databases:",
        "worker_enter_db": "Enter database name (0 — back):",
        "worker_target_group": "Enter target group (without @):",
        "worker_available_accounts": "Available accounts:",
        "worker_enter_account": "Enter account name (0 — back):",
        "worker_enter_limit": "Enter limit (0 — back):",
        "worker_finished": "Worker finished.",
        "worker_no_db": "No group databases available.",
        "worker_no_accounts": "No available accounts.",
        "worker_account_not_found": "Account not found."
    }
}