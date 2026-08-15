# Настройка логирования (если нужно записывать ошибки и события в файл game.log).

import logging
from datetime import datetime


# Настройка логирования
def setup_logger(name='game_logger', log_file='game.log', level=logging.INFO):
    """Создаёт и настраивает логгер"""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Хэндлер для записи в файл
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(level)

    # Хэндлер для вывода в консоль (опционально)
    # console_handler = logging.StreamHandler()
    # console_handler.setLevel(logging.WARNING)  # В консоль только предупреждения и ошибки

    # Формат сообщений
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    # console_handler.setFormatter(formatter)

    # Добавляем хэндлеры
    logger.addHandler(file_handler)
    # logger.addHandler(console_handler)

    return logger


# Создаём один экземпляр логгера для всего проекта
logger = setup_logger()
