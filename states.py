import telebot
from telebot.handler_backends import State, StatesGroup


class UserState(StatesGroup):
    base = State()
    change_city = State()
    history = State()