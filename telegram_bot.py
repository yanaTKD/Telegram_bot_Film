import telebot
from telebot import types
from get_film import receipt_film, receipt_rate

zhanr = ['боевик', 'биография', 'детектив', 'документальный', 'драма', 'комедия', 'короткометражка', 'мелодрама',
         'мультфильм', 'приключения', 'семейный', 'триллер', 'ужасы', 'фантастика', 'фэнтези']
serials = ['1 сезон', '2-3 сезона', '4-5 сезонов', '6-7 сезонов', '8-9 сезонов', 'больше 10 сезонов']
rate = ['8-10', '6-8', '4-6', '< 4']
countries_sp = ['США', 'Великобритания', 'Испания', 'Италия', 'Германия', 'Бразилия', 'Япония', 'Франция', 'Мальта',
                'Марокко', 'Дания', 'Швеция', 'Мексика', 'Россия', 'Канада', 'Новая Зеландия', 'Швейцария', 'Индия',
                'ЮАР',
                'Ирландия', 'Нидерланды', 'Аргентина', 'Люксембург', 'Австралия', 'Гонконг', 'Норвегия', 'Чехия',
                'Словения', 'Босния и Герцеговина', 'Австрия', 'Вьетнам', 'Люксембург', 'Китай', 'Германия(ФРГ)',
                'Монако']
select_zhanr = []

bot = telebot.TeleBot('5113832258:AAFseARQOb3oB8mdhhWGsVHFXqqqi9ujuUk')


@bot.message_handler(commands=["start"])
def start(m):
    markup = types.InlineKeyboardMarkup()
    item1 = types.InlineKeyboardButton(text="Фильм", callback_data='фильм')
    item2 = types.InlineKeyboardButton(text="Сериал", callback_data='сериал')
    markup.add(item1, item2)
    bot.send_message(m.chat.id, "Привет!")
    bot.send_message(m.chat.id,
                     "Это телеграм бот, который поможет тебе выбрать интересный фильм или сериал для приятного времяпровождения)")
    bot.send_message(m.chat.id, "Что желаешь посмотреть? Фильм или сериал?", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def answer(call):
    if call.data == 'фильм':
        markup_reply = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.InlineKeyboardButton('боевик')
        item2 = types.InlineKeyboardButton('биография')
        item3 = types.InlineKeyboardButton('детектив')
        item4 = types.InlineKeyboardButton('документальный')
        item5 = types.InlineKeyboardButton('драма')
        item6 = types.InlineKeyboardButton('комедия')
        item7 = types.InlineKeyboardButton('короткометражка')
        item8 = types.InlineKeyboardButton('мелодрама')
        item9 = types.InlineKeyboardButton('мультфильм')
        item10 = types.InlineKeyboardButton('приключения')
        item11 = types.InlineKeyboardButton('семейный')
        item12 = types.InlineKeyboardButton('триллер')
        item13 = types.InlineKeyboardButton('ужасы')
        item14 = types.InlineKeyboardButton('фантастика')
        item15 = types.InlineKeyboardButton('фэнтези')

        markup_reply.add(item1, item2, item3, item4, item5, item6, item7, item8, item9,
                         item10, item11, item12, item13, item14, item15)
        bot.send_message(call.message.chat.id, 'Какой жанр ты предпочитаешь?', reply_markup=markup_reply)

    elif call.data == 'сериал':
        markup_reply = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.InlineKeyboardButton('1 сезон')
        item2 = types.InlineKeyboardButton('2-3 сезона')
        item3 = types.InlineKeyboardButton('4-5 сезонов')
        item4 = types.InlineKeyboardButton('6-7 сезонов')
        item5 = types.InlineKeyboardButton('8-9 сезонов')
        item6 = types.InlineKeyboardButton('больше 10 сезонов')

        markup_reply.add(item1, item2, item3, item4, item5, item6)
        bot.send_message(call.message.chat.id, 'Какую продолжительность сериала предпочитаете?',
                         reply_markup=markup_reply)


@bot.message_handler(content_types=['text'])
def get_text(message):
    select_zhanr.append(message.text)
    if message.text in zhanr:
        markup_reply2 = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.InlineKeyboardButton('Смотреть всё')
        item2 = types.InlineKeyboardButton('По рейтингу')
        item3 = types.InlineKeyboardButton('По стране')
        item4 = types.InlineKeyboardButton('По году выпуска')
        markup_reply2.add(item1, item2, item3, item4)
        bot.send_message(message.chat.id, 'По каким критериям хотите выбрать фильм?', reply_markup=markup_reply2)
    elif message.text == 'Смотреть всё' and select_zhanr[0] in zhanr:
        zapros = 'Смотреть всё'
        a = receipt_film(select_zhanr[0], zapros)
        bot.send_message(message.chat.id, a[2])
        bot.send_message(message.chat.id, a[0])
        bot.send_message(message.chat.id, a[1])
        select_zhanr.clear()
    elif message.text == 'По рейтингу' and select_zhanr[0] in zhanr:
        markup_reply3 = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.InlineKeyboardButton('8-10')
        item2 = types.InlineKeyboardButton('6-8')
        item3 = types.InlineKeyboardButton('4-6')
        item4 = types.InlineKeyboardButton('< 4')
        markup_reply3.add(item1, item2, item3, item4)
        bot.send_message(message.chat.id, 'По какому рейтингу хотите выбрать фильм?', reply_markup=markup_reply3)
        select_zhanr.clear()


    elif message.text in rate and select_zhanr[0] in zhanr:
        zapros = message.text
        a = receipt_rate(select_zhanr[0], zapros)
        bot.send_message(message.chat.id, a[2])
        bot.send_message(message.chat.id, a[0])
        bot.send_message(message.chat.id, a[1])
        select_zhanr.clear()

    elif message.text in serials:
        markup_reply2 = types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1 = types.InlineKeyboardButton('Смотреть всё')
        item2 = types.InlineKeyboardButton('По рейтингу')
        item3 = types.InlineKeyboardButton('По киностудии')
        item4 = types.InlineKeyboardButton('По году выпуска')
        markup_reply2.add(item1, item2, item3, item4)
        bot.send_message(message.chat.id, 'По каким критериям хотите выбрать сериал?',
                         reply_markup=markup_reply2)
    print(message.text, select_zhanr)


'''@bot.message_handler(content_types=['text'])
def get_text(message):
    '''

'''@bot.message_handler(content_types=['text'])
def get_text(message):
    markup_reply = types.ReplyKeyboardMarkup(resize_keyboard=True)
    if message.text == 'боевик':
        bot.send_message(message.chat.id, 'боевик')
        bot.send_message(message.chat.id, 'боевик')
    elif message.text == 'биография':
        bot.send_message(message.chat.id, 'биография')
    elif message.text == 'детектив':
        bot.send_message(message.chat.id, 'детектив')
    elif message.text == 'документальный':
        bot.send_message(message.chat.id, 'документальный')
    elif message.text == 'драма':
        bot.send_message(message.chat.id, 'драма')
    elif message.text == 'комедия':
        bot.send_message(message.chat.id, 'комедия')
    elif message.text == 'короткометражка':
        bot.send_message(message.chat.id, 'короткометражка')
    elif message.text == 'мелодрама':
        bot.send_message(message.chat.id, 'мелодрама')
    elif message.text == 'мультфильм':
        bot.send_message(message.chat.id, 'мультфильм')
    elif message.text == 'приключения':
        bot.send_message(message.chat.id, 'приключения')
    elif message.text == 'семейный':
        bot.send_message(message.chat.id, 'семейный')
    elif message.text == 'триллер':
        bot.send_message(message.chat.id, 'триллер')
    elif message.text == 'ужасы':
        bot.send_message(message.chat.id, 'ужасы')
    elif message.text == 'фантастика':
        bot.send_message(message.chat.id, 'фантастика')
    elif message.text == 'фэнтези':
        bot.send_message(message.chat.id, 'фэнтези')
    elif message.text == '1 сезон':
        bot.send_message(message.chat.id, '1 сезон')
    elif message.text == '2-3 сезона':
        bot.send_message(message.chat.id, '2-3 сезона')
    elif message.text == '4-5 сезонов':
        bot.send_message(message.chat.id, '4-5 сезонов')
    elif message.text == '6-7 сезонов':
        bot.send_message(message.chat.id, '6-7 сезонов')
    elif message.text == '8-9 сезонов':
        bot.send_message(message.chat.id, '8-9 сезонов')
    elif message.text == 'больше 10 сезонов':
        bot.send_message(message.chat.id, 'больше 10 сезонов')'''

bot.polling(none_stop=True, interval=0)
