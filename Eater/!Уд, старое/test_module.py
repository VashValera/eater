import logging


def run_test():

    print("\n✅ Тестовый модуль запущен")

    logging.info("Test module started")

    user_input = input("Введите любое значение: ")

    logging.debug(f"User entered: {user_input}")

    if user_input == "error":
        raise ValueError("Вы вызвали тестовую ошибку!")

    print(f"Вы ввели: {user_input}")
    logging.info("Test module finished successfully")