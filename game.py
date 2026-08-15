import random
from ui import *
from user import *
from logger import logger


def play_game(name, max_g_c):
    logger.info(f"Игра начата. Игрок: {name}, сложность: {max_g_c}")
    number = random.randint(1, 100)
    print_welcome(name, max_g_c)
    guess_count = 0
    win = 'Поражение'

    while guess_count != max_g_c:
        guess_count += 1
        try:
            print_attempt(guess_count, max_g_c)
            n = int(input('Введите число: '))
        except ValueError:
            print('Ошибка! Введите целое число!')
            logger.warning("Пользователь ввёл не число")
            guess_count -= 1  # не засчитываем попытку
            continue  # возвращаемся к началу цикла

        if n == number:
            print_congratulations(name, guess_count)
            win = 'Победа'
            break
        elif n < number:
            if guess_count < max_g_c:
                print_hint('Загаданное число больше! Попробуйте еще раз!', max_g_c - guess_count)
        elif n > number:
            if guess_count < max_g_c:
                print_hint('Загаданное число меньше! Попробуйте еще раз!', max_g_c - guess_count)
    else:
        print_game_over(number)
    return number, win, guess_count


def choose_difficulty():
    print('Выберите уровень сложности:')
    print('1 - Лёгкий (10 попыток)')
    print('2 - Средний (7 попыток)')
    print('3 - Сложный (5 попыток)')

    while True:
        choice = input('Ваш выбор (1/2/3): ')
        if choice == '1':
            return 10
        elif choice == '2':
            return 7
        elif choice == '3':
            return 5
        else:
            print('Неверный ввод. Попробуйте снова.')
            logger.warning("Пользователь ввёл не число")


def game_session(name):
    # управляет повторными играми
    win_count = 0
    lose_count = 0
    while True:
        max_guess_count = choose_difficulty()
        number, win, guess_count = play_game(name, max_guess_count)
        save_score(name, max_guess_count, number, win, guess_count)
        if win == "Победа":
            win_count += 1
        else:
            lose_count += 1

        if not ask_play_again():
            break
    return win_count, lose_count
