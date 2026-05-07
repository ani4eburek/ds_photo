import webbrowser

import telebot
from telebot import types

bot = telebot.TeleBot('8136635288:AAGY1em_TZbtpBW1dY4vpkukV_eSA1wP-PM')


@bot.message_handler(commands=['start'])
def start(message):
    # СОЗДАЕМ КНОПКИ
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)  # resize_keyboard для красоты

    knopka1 = types.KeyboardButton('Узнать какая погода')
    knopka2 = types.KeyboardButton('Так и быть, открой 1 раз у меня порно')
    knopka3 = types.KeyboardButton('Хочешь фотку?')

    markup.row(knopka1, knopka2)
    markup.row(knopka3)

    # ОТПРАВЛЯЕМ ПРИВЕТСТВИЕ С КНОПКАМИ
    bot.send_message(
        message.chat.id,
        'Привет! Выбери действие:',
        reply_markup=markup
    )

    # ❌ НЕ НУЖНО: bot.register_next_step_handler(message, prikol)
    # Убираем эту строку!


# ✅ Вместо register_next_step_handler - обычный обработчик всех сообщений
@bot.message_handler()
def handle_buttons(message):
    if message.text == 'Узнать какая погода':
        bot.send_message(message.chat.id, 'Посмотри на болт')

    elif message.text == 'Так и быть, открой 1 раз у меня порно':
              webbrowser.open('https://porno365.plus/categories')
    elif message.text == 'Хочешь фотку?':
        try:
            # Добавим обработку ошибок
            file = open('./photo.jpg', 'rb')
            bot.send_photo(message.chat.id, file)
            file.close()  # Не забываем закрыть файл
        except FileNotFoundError:
            bot.send_message(message.chat.id, 'Фотка пока не загружена, сорян')
        except Exception as e:
            bot.send_message(message.chat.id, f'Ошибка: {e}')


bot.polling(none_stop=True)