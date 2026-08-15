# Сохранение результатов в scores.txt, чтение и вывод таблицы рекордов.
from datetime import datetime
from logger import logger


def save_score(name, max_attempts, number, win, attempts):
    now = datetime.now()
    # Форматируем дату и время в читаемый вид
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    with open('scores.txt', 'a', encoding ='utf-8') as f:
        if win == 'Победа':
            f.write(f"{name} | {max_attempts} попыток | число {number} | {win}  за {attempts} попыток| {timestamp}\n")
        else:
            f.write(f"{name} | {max_attempts} попыток | число {number} | {win} | {timestamp}\n")


def load_scores():
    """Возвращает список строк из файла scores.txt"""
    try:
        with open('scores.txt', 'r', encoding='utf-8') as data:
            return data.readlines()  # возвращаем список строк
    except FileNotFoundError:
        logger.error("Файл scores.txt не найден")
        return []  # если файла нет — возвращаем пустой список


def save_score_one_seccion(name, max_attempts, number, win, attempts):
    now = datetime.now()
    # Форматируем дату и время в читаемый вид
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    with open('scores.txt', 'a', encoding ='utf-8') as f:
        if win == 'Победа':
            f.write(f"{name} | {max_attempts} попыток | число {number} | {win}  за {attempts} попыток| {timestamp}\n")
        else:
            f.write(f"{name} | {max_attempts} попыток | число {number} | {win} | {timestamp}\n")