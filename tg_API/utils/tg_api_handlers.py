import random
import re
import telebot
from telebot import types, custom_filters
from settings import TgSettings
from states import UserState
from site_API.utils import site_api_handler

from database.common.models import db, History
from database.core import crud

db_write = crud.create()
db_read = crud.retrieve(id_user=None)
tg = TgSettings()

bot = telebot.TeleBot(tg.bot_token.get_secret_value())


@bot.message_handler(commands=['start'])
def start(message):
    """
    Функция работающая по команде /start. Выводит текст и предлагает 3 кнопки для дальнейших действий
    :param message: сообщение
    :return: None
    """
    bot.set_state(message.from_user.id, UserState.base, message.chat.id)
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("/start")
    btn2 = types.KeyboardButton("/help")
    btn3 = types.KeyboardButton("/history")
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id,
                     text="Привет, {0.first_name}! Я бот для просмотра погоды в разных городах. "
                          "Если нужна помощь, то напиши /help".format(
                         message.from_user), reply_markup=markup)


@bot.message_handler(state=UserState.change_city)
def city_get(message):
    """
    Функция работающая после вызова команды /city. Ищет город, выводит информацию о погоде и запрашивает следующее
    действие
    :param message: сообщение
    :return: None
    """
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("/start")
    btn2 = types.KeyboardButton("/city")
    btn3 = types.KeyboardButton("/history")
    btn4 = types.KeyboardButton("/stop")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, 'Ищем город...')
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['name'] = message.text
    resp = site_api_handler._make_response(city=message.text)
    data = [{'user_id': message.from_user.id, 'user_name': message.from_user.first_name, 'request': resp}]
    db_write(db, History, data)
    bot.send_message(message.chat.id, text=resp)
    bot.send_message(message.chat.id, text='Что-нибудь еще? Выберете команду.', reply_markup=markup)
    bot.set_state(message.from_user.id, UserState.base, message.chat.id)


@bot.message_handler(commands=['help'])
def help_message(message):
    """
    Функция работающая по команде /help. Выводит текст и предлагает команды для дальнейших действий
    :param message: сообщение
    :return: None
    """
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("/start")
    btn2 = types.KeyboardButton("/city")
    btn3 = types.KeyboardButton("/history")
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id, 'По команде /city я могу получить информацию о погоде в городах.\n'
                                      'Воспользовавшись командой /history ты получишь историю 10 последних запросов.\n'
                                      'По команде /start ты вернешься в главное меню.\n'
                                      'Выбери следующее действие.',
                     reply_markup=markup)


@bot.message_handler(commands=['city'])
def city_message(message):
    """
    Функция вызывающаяся по команде /city. Предлагает ввести город и меняет статус
    пользователя на 'статус выбора города'. Перенаправляет в функцию city_get
    :param message: сообщение
    :return: None
    """
    bot.send_message(message.chat.id, 'Выберите город')
    bot.set_state(message.from_user.id, UserState.change_city, message.chat.id)


@bot.message_handler(commands=['history'])
def help_message(message):
    """
    Функция работающая по команде /history. Выводит историю из 10 последних запросов
    :param message: сообщение
    :return: None
    """
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("/start")
    btn2 = types.KeyboardButton("/city")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, 'История запросов',
                     reply_markup=markup)

    retrieved = db_read(db, History, History.request, id_user=message.from_user.id)
    text = ''

    for elem in retrieved:
        transfer = re.findall(r"[^'(),]", elem.request)
        text += ''.join(transfer) + '\n'
    print(text)
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=['stop'])
def stop_messages(message):
    """
    Функция работающая по команде /stop. Прощается с пользователем
    :param message: сообщение
    :return: None
    """
    bot.reply_to(message, text='До свидания {0.first_name}!'.format(message.from_user))


@bot.message_handler(func=lambda message: True)
def error_messages(message):
    """
    Функция отвечающая на любые сообщения которые не знает
    :param message: сообщение
    :return: None
    """
    text = ['Неизвестная команда', 'Что это значит?', 'Моя твоя не понимать']
    bot.reply_to(message, text=random.choice(text))


bot.add_custom_filter(custom_filters.StateFilter(bot))

if __name__ == '__main__':
    bot.infinity_polling()
