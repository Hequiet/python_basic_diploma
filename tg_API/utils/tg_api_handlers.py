import random

import telebot
from telebot import types, custom_filters
from telebot.handler_backends import State, StatesGroup
from settings import TgSettings
from site_API.utils import site_api_handler


tg = TgSettings()

bot = telebot.TeleBot(tg.tg_api_key.get_secret_value())


class UserState(StatesGroup):
    base = State()
    change_city = State()
    history = State()


@bot.message_handler(commands=['start'])
def start(message):
    # bot.set_state(message.from_user.id, UserState.base, message.chat.id)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("/help")
    btn2 = types.KeyboardButton("/start")
    btn3 = types.KeyboardButton("/history")
    btn4 = types.KeyboardButton("❓ Задать вопрос")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id,
                     text="Привет, {0.first_name}! Я бот для просмотра погоды в разных городах. "
                          "Если нужна помощь, то напиши /help".format(
                         message.from_user), reply_markup=markup)


@bot.message_handler(state=UserState.base)
def name_get(message):
    bot.send_message(message.chat.id, 'Ищем город...')
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['name'] = message.text
    print(data)
    resp = site_api_handler._make_response(city=message.text)
    bot.send_message(message.chat.id, text=resp)
    bot.set_state(message.from_user.id, UserState.change_city, message.chat.id)


@bot.message_handler(commands=['help'])
def help_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("/start")
    btn2 = types.KeyboardButton("/city")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, 'Я позволяет получить информацию о погоде в городах. Так же'
                                      'могу отсортировать погоду в разных городах по возрастанию и убыванию.'
                                      'Выбери следующее действие',
                     reply_markup=markup)


@bot.message_handler(commands=['city'])
def city_message(message):
    bot.send_message(message.chat.id, 'Выберите город')
    bot.set_state(message.from_user.id, UserState.base, message.chat.id)

@bot.message_handler(func=lambda message: True)
def error_messages(message):
    text = ['Неизвестная команда', 'Что это значит?', 'Моя твоя не понимать']
    bot.reply_to(message, text=random.choice(text))


bot.add_custom_filter(custom_filters.StateFilter(bot))

if __name__ == '__main__':
    bot.infinity_polling()
