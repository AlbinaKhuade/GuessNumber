# Все функции для взаимодействия с пользователем: вывод меню, запрос выбора, показ сообщений, форматирование вывода.
from score_manager import *


def show_menu():
    print("\n===== УГАДАЙ ЧИСЛО =====")
    print("1. Новая игра")
    print("2. Таблица рекордов")
    print("3. Выйти")


def get_choice():
    return input("Ваш выбор: ")


def print_welcome(name, max_attempts):
    print('----------------------- Начинаем -----------------------!')
    print(f"\n{name}! Я загадал число от 1 до 100. У тебя {max_attempts} попыток!")


def print_attempt(attempt, max_attempts):
    print(f"Попытка {attempt} из {max_attempts}.")


def print_hint(hint, remaining):
    print(f"{hint} Осталось попыток: {remaining}")


def print_separator():
    print('--------------------------------------------------------')


def print_game_over(number):
    print(f"Попытки закончились. Загаданное число было: {number}")


def print_congratulations(name, attempt):
    print(f'{name}, поздравляю! Вы угадали загаданное число за {attempt} попыток.')


def show_scores():
    scores = load_scores()  # получаем список из score_manager
    if not scores:
        print("Пока нет сохранённых результатов.")
    else:
        print("\n=============== РЕЗУЛЬТАТЫ ИГР ===============")
        for line in scores:
            print(line.strip())


def ask_play_again():
    while True:
        answer = input('Хотите сыграть еще раз? Введите Да(Д/д) или Нет (Н/н): ').strip().lower()
        if answer in ("да", "д", "y", "yes"):
            return True
        elif answer in ("нет", "н", "n", "no"):
            return False
        else:
            print('Пожалуйста, ответьте "да" или "нет".')


def show_session_results(name, wins, losses):
    print(f"\n============== ИТОГИ СЕССИИ ==============")
    print(f'Игрок: {name}')
    print(f"Побед: {wins}")
    print(f"Поражений: {losses}")
    print("==============================================\n")