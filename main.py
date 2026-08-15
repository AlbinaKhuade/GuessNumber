from ui import *
from game import *
from logger import logger


def main():
    while True:
        show_menu()
        choice = get_choice()
        if choice == '1':
            name = welcome()
            wins, losses = game_session(name)
            show_session_results(name, wins, losses)
        elif choice == '2':
            show_scores()
        elif choice == '3':
            break
        else:
            print("Неверный ввод!")
            logger.warning("Пользователь ввёл не число")


if __name__ == '__main__':
    main()
