# Ввод имени пользователя, приветствие, проверка на пустой ввод.
from ui import *


def welcome():
    print_separator()
    name = input('Введите Ваше имя: ')
    print_separator()
    print(f'{name}, добро пожаловать в игру! И удачи!')
    return name
