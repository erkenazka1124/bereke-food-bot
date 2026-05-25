import telebot
from telebot import types
import random

TOKEN = "8649275312:AAFg7glnvxpWqRb8-TRN2lII3SXNRUYKgAo"

bot = telebot.TeleBot(TOKEN)
ADMIN_ID = 5125421757
users = set()

recipes = {

    "🍲 Казахский плов": {
        "photo": "https://images.gastronom.ru/aovMYcGLbHtuJwEZdn2yUPxww-dA-zfM3dexGT3u-JY/pr:content-group-preview-image/g:ce/rs:auto:0:0:0/L2Ntcy9hbGwtaW1hZ2VzL2U3ODk0OGExLWE0ZjQtNGRjNS1hZjNiLTQ2MmNhMmY5ODgyNi5qcGc.webp",

        "text": (
            "🍲 Казахский плов\n\n"

            "🛒 Ингредиенты:\n"
            "• Говядина — 500 г\n"
            "• Рис — 400 г\n"
            "• Морковь — 2 шт\n"
            "• Лук — 2 шт\n"
            "• Масло — 100 мл\n"
            "• Соль и специи — по вкусу\n\n"

            "👩‍🍳 Приготовление:\n"
            "1. Нарежьте мясо кубиками.\n"
            "2. Обжарьте лук до золотистого цвета.\n"
            "3. Добавьте мясо и жарьте 10 минут.\n"
            "4. Добавьте морковь соломкой.\n"
            "5. Засыпьте промытый рис.\n"
            "6. Налейте воду и готовьте под крышкой 30 минут 😭"
        ),

        "video": "https://youtu.be/gG6zB5xjxW4?si=3ixvpfgXNlzYGQlL"
    },

    "🥟 Манты": {
        "photo": "https://i.ytimg.com/vi/e6SyMp-nOf0/maxresdefault.jpg",

        "text": (
            "🥟 Манты\n\n"

            "🛒 Ингредиенты:\n"
            "• Мука — 500 г\n"
            "• Вода — 250 мл\n"
            "• Говядина — 400 г\n"
            "• Лук — 3 шт\n"
            "• Соль и перец — по вкусу\n\n"

            "👩‍🍳 Приготовление:\n"
            "1. Замесите мягкое тесто.\n"
            "2. Оставьте тесто на 20 минут.\n"
            "3. Нарежьте мясо и лук мелко.\n"
            "4. Раскатайте тесто.\n"
            "5. Сделайте манты.\n"
            "6. Готовьте на пару 40 минут 😭"
        ),

        "video": "https://youtu.be/AgyQHsxHsN8?si=XJsHB3rTQ63XIbeu"
    },

    "🥐 Самса": {
        "photo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ1kYBK8ove1yCTo92L5hO9ZoBt0JznhncRTQ&s",

        "text": (
            "🥐 Самса\n\n"

            "🛒 Ингредиенты:\n"
            "• Мука — 500 г\n"
            "• Вода — 250 мл\n"
            "• Курица — 400 г\n"
            "• Лук — 2 шт\n"
            "• Масло — 50 мл\n\n"

            "👩‍🍳 Приготовление:\n"
            "1. Замесите тесто.\n"
            "2. Оставьте тесто отдохнуть.\n"
            "3. Приготовьте начинку.\n"
            "4. Раскатайте тесто и вырежьте круги.\n"
            "5. Добавьте начинку.\n"
            "6. Выпекайте 35 минут 😭"
        ),

        "video": "https://youtu.be/cQTfGZbJKYw?si=qOx3Hf2UVRFgkWym"
    },

    "🌭 Сосиски в тесте": {
        "photo": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR0aRRPY5rx3uApXt03sP5q6AZBITNYPn5aog&s",

        "text": ( 
            "🌭 Сосиски в тесте\n\n"

            "🛒 Ингредиенты:\n"
            "• Сосиски — 8 шт\n"
            "• Мука — 400 г\n"
            "• Молоко — 200 мл\n"
            "• Дрожжи — 10 г\n"
            "• Яйцо — 1 шт\n\n"

            "👩‍🍳 Приготовление:\n"
            "1. Замесите дрожжевое тесто.\n"
            "2. Оставьте подниматься 1 час.\n"
            "3. Разделите тесто.\n"
            "4. Заверните сосиски.\n"
            "5. Смажьте яйцом.\n"
            "6. Выпекайте до румяности 😭"
        ),

        "video": "https://youtu.be/XW21zCTityo?si=dkwo50Id3S-J4PBb"
    },
    
    "🥩 Мясо по-тайски": {
    "photo": "https://myasoy.ru/wp-content/uploads/2021/06/myaso-po-tajski-s-bolgarskim-percem.png",
    "text": (
        "🥩 Мясо по-тайски\n\n"

        "🛒 Ингредиенты:\n"
        "• Говядина — 400 г\n"
        "• Болгарский перец — 1 шт\n"
        "• Лук — 1 шт\n"
        "• Морковь — 1 шт\n"
        "• Соевый соус — 4 ст. ложки\n"
        "• Чеснок — 2 зубчика\n"
        "• Масло — 2 ст. ложки\n"
        "• Соль и специи — по вкусу\n\n"

        "👩‍🍳 Приготовление:\n"
        "1. Нарежьте мясо тонкими полосками.\n"
        "2. Замаринуйте в соевом соусе на 20 минут.\n"
        "3. Нарежьте овощи соломкой.\n"
        "4. Обжарьте мясо на сильном огне.\n"
        "5. Добавьте овощи и чеснок.\n"
        "6. Готовьте ещё 5–7 минут 😭"
    ),
    "video": "https://youtu.be/tZwogyRXWSg?si=eHhUamynR_feBBav"
},

"🥗 Оливье": {
    "photo": "https://images.gastronom.ru/sI2Z_hS9qg62A_PIvSNDCqpsBvIKqOpRSYTVehfE9KA/pr:recipe-cover-image/g:ce/rs:auto:0:0:0/L2Ntcy9hbGwtaW1hZ2VzL2QxOTg4MmNjLTU1YjAtNDQ5ZS05Nzc3LTkzNDUzNGYxMzZkMi5qcGc.webp",
    "text": (
        "🥗 Оливье\n\n"

        "🛒 Ингредиенты:\n"
        "• Картофель — 3 шт\n"
        "• Морковь — 1 шт\n"
        "• Яйца — 4 шт\n"
        "• Колбаса — 300 г\n"
        "• Огурцы маринованные — 3 шт\n"
        "• Горошек — 1 банка\n"
        "• Майонез — 4 ст. ложки\n"
        "• Соль — по вкусу\n\n"

        "👩‍🍳 Приготовление:\n"
        "1. Отварите картофель, морковь и яйца.\n"
        "2. Нарежьте все ингредиенты кубиками.\n"
        "3. Добавьте горошек.\n"
        "4. Заправьте майонезом.\n"
        "5. Хорошо перемешайте 😭"
    ),
    "video": "https://youtu.be/Z5WK43Ov7lw?si=iTeRey5lO_trRSV0"
},

"🍞 Бауырсаки": {
    "photo": "https://i.ytimg.com/vi/GdP2vJqxwj8/maxresdefault.jpg",
    "text": (
        "🍞 Бауырсаки\n\n"

        "🛒 Ингредиенты:\n"
        "• Мука — 500 г\n"
        "• Молоко — 250 мл\n"
        "• Дрожжи — 1 ст. ложка\n"
        "• Сахар — 1 ст. ложка\n"
        "• Соль — 1 ч. ложка\n"
        "• Яйцо — 1 шт\n"
        "• Масло — для жарки\n\n"

        "👩‍🍳 Приготовление:\n"
        "1. Смешайте тёплое молоко, дрожжи и сахар.\n"
        "2. Добавьте яйцо, соль и муку.\n"
        "3. Замесите мягкое тесто.\n"
        "4. Оставьте тесто на 1 час.\n"
        "5. Раскатайте и нарежьте кусочки.\n"
        "6. Обжарьте в горячем масле до золотистого цвета 😭"
    ),
    "video": "https://youtu.be/2OsjWGmSm3E?si=tAIQ85YP-RSlAFd8"
},
}

today_foods = [

{
    "title": "🥟 Сегодня день мантов!",

    "photo": "https://img.iamcook.ru/old/upl/recipes/zen/u-9220f3f2fc6c3ad9f2c4e3be48389be2.JPG",

    "text":
    "🥟 Манты — одно из самых любимых блюд Центральной Азии 😭\n\n"

    "✨ Сочные, ароматные и очень сытные.\n"
    "Идеально подходят для семейного дастархана.\n\n"

    "📚 Интересный факт:\n"
    "Идея блюда манты впервые появилась примерно "
    "в III веке нашей эры — около 225 года.\n"

    "Создание блюда приписывают китайскому "
    "полководцу Чжугэ Ляну 👀\n\n"

    "🎥 Смотрите полный рецепт на YouTube:",

    "video": "https://youtu.be/AgyQHsxHsN8?si=HqfdXs2zXNZc2O2d"
},

{
    "title": "🔥 Сегодня день Қуырдақ!",

    "photo": "https://djama.kz/wp-content/uploads/2024/02/img_8958-1.jpg",

    "text":
    "🔥 Қуырдақ — традиционное казахское блюдо "
    "из мяса и субпродуктов 😭\n\n"

    "✨ Очень ароматное, сытное и домашнее блюдо.\n\n"

    "📚 Интересный факт:\n"
    "Название блюда происходит от слова "
    "«Қуыру» — жарить 👀\n\n"

    "🎥 Смотрите рецепт на YouTube:",

    "video": "https://youtu.be/wg1GALtACK4?si=ClU7IRJzfkUHOzQq"
},

{
    "title": "🍩 Сегодня день бауырсаков!",

    "photo": "https://i.ytimg.com/vi/GdP2vJqxwj8/maxresdefault.jpg",

    "text":
    "🍩 Бауырсаки — символ домашнего уюта "
    "и семейного дастархана 😭\n\n"

    "✨ Воздушные, мягкие и очень вкусные.\n\n"

    "📚 Интересный факт:\n"
    "Слово «Бауырсақ» связано с понятиями:\n"
    "«брат», «родство» и «объединение» 👀\n\n"

    "Традиционно бауырсаки собирают всю семью "
    "за одним столом.\n\n"

    "🎥 Смотрите рецепт на YouTube:",

    "video": "https://youtu.be/2OsjWGmSm3E?si=Rva-0-t_IbswimVB"
},

{
    "title": "🍲 Сегодня день рассольника!",

    "photo": "https://images.gastronom.ru/uUbM4s_7-a8JiqZoglYiiLFbADD9W8Tdq35G6Z3wXPk/pr:content-group-preview-image/g:ce/rs:auto:0:0:0/L2Ntcy9hbGwtaW1hZ2VzL2UwNTY5YmIzLTI3NGYtNDUyOS1hYjhlLWI2NDQwYzdhMGQ0MS5qcGc.webp",

    "text":
    "🍲 Рассольник — насыщенный и согревающий суп 😭\n\n"

    "✨ Отлично подходит для уютного обеда.\n\n"

    "📚 Интересный факт:\n"
    "Перловка, овощи и рассол помогают "
    "пищеварению и поддерживают "
    "водно-солевой баланс организма 👀\n\n"

    "🎥 Смотрите рецепт на YouTube:",

    "video": "https://youtu.be/wMgaK1p9vtY?si=K5ov3OBzNDWxgquz"
},

{
    "title": "🍛 Сегодня день плова!",

    "photo": "https://images.gastronom.ru/aovMYcGLbHtuJwEZdn2yUPxww-dA-zfM3dexGT3u-JY/pr:content-group-preview-image/g:ce/rs:auto:0:0:0/L2Ntcy9hbGwtaW1hZ2VzL2U3ODk0OGExLWE0ZjQtNGRjNS1hZjNiLTQ2MmNhMmY5ODgyNi5qcGc.webp",

    "text":
    "🍛 Плов — легендарное блюдо Востока 😭\n\n"

    "✨ Ароматный рис, мясо и специи "
    "создают идеальное сочетание.\n\n"

    "📚 Интересный факт:\n"
    "Самый большой плов в мире "
    "весил почти 6 тонн 👀\n"

    "Его приготовили в Ташкенте "
    "в 2017 году.\n\n"

    "🎥 Смотрите рецепт на YouTube:",

    "video": "https://youtu.be/gG6zB5xjxW4?si=znZo-P1W-9U-Emde"
}

]

def main_menu():

    markup = types.InlineKeyboardMarkup(row_width=2)

    btn1 = types.InlineKeyboardButton(
        "🍲 Найти рецепт",
        callback_data="recipes"
    )

    btn2 = types.InlineKeyboardButton(
        "🤔 Что приготовить?",
        callback_data="what_cook"
    )

    btn3 = types.InlineKeyboardButton(
        "📺 YouTube",
        callback_data="youtube"
    )

    btn4 = types.InlineKeyboardButton(
        "🎵 TikTok",
        callback_data="tiktok"
    )

    btn5 = types.InlineKeyboardButton(
        "👩‍🍳 О нас",
        callback_data="about"
    )

    btn6 = types.InlineKeyboardButton(
        "📊 Факты о канале",
        callback_data="facts"
    )

    btn7 = types.InlineKeyboardButton(
        "📦 Заказать",
        callback_data="order"
    )

    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    markup.add(btn7)

    return markup

@bot.message_handler(commands=['start'])
def start(message):

    users.add(message.chat.id)

    markup = main_menu()

    text = (
        "✨ Привет! Добро пожаловать в мир вкусной домашней кухни 🍳\n\n"

        "Я — бот канала Bereke Food 👀\n\n"

        "Здесь вы найдёте:\n"
        "• 🍲 домашние горячие блюда\n"
        "• 🥗 салаты и закуски\n"
        "• 🍰 десерты и выпечку\n"
        "• 📹 новые рецепты и видео\n"
        "• ✨ идеи для вкусного ужина каждый день\n\n"

        "😭🍜 Нажимай кнопки ниже и выбирай, "
        "что приготовить сегодня!"
    )

    bot.send_message(
        message.chat.id,
        text,
        reply_markup=markup
    )


@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    if call.data == "recipes":

      markup = types.InlineKeyboardMarkup(row_width=2)

      for recipe_name in recipes:

        btn = types.InlineKeyboardButton(
            recipe_name,
            callback_data=f"recipe_{recipe_name}"
        )

        markup.add(btn)

      back_btn = types.InlineKeyboardButton(
      "⬅️ Назад",
      callback_data="main_menu"
      )

      markup.add(back_btn)

      bot.send_message(
      call.message.chat.id,
      "🍲 Выберите рецепт 👀",
      reply_markup=markup
      )

    elif call.data.startswith("recipe_"):

        recipe_name = call.data.replace("recipe_", "")

        recipe = recipes[recipe_name]

        markup = types.InlineKeyboardMarkup()

        back_btn = types.InlineKeyboardButton(
    "⬅️ К рецептам",
    callback_data="recipes"
)

        video_btn = types.InlineKeyboardButton(
            "🎬 Смотреть видео",
            url=recipe["video"]
        )

        markup.add(video_btn)
        markup.add(back_btn)

        bot.send_photo(
            call.message.chat.id,
            recipe["photo"],
            caption=recipe["text"],
            reply_markup=markup
        )
      

    elif call.data == "youtube":

        markup = types.InlineKeyboardMarkup()

        back_btn = types.InlineKeyboardButton(
    "⬅️ Назад",
    callback_data="main_menu"
)

        youtube_btn = types.InlineKeyboardButton(
            "📺 Перейти на YouTube",
            url="https://youtube.com/@bereke_food?si=VwCnMCXzdChZL237"
        )

        markup.add(youtube_btn)
        markup.add(back_btn)

        text = (
            "📺 Bereke Food — уютный кулинарный канал 👀🍳\n\n"

            "На канале вы найдёте:\n"
            "• 🍲 горячие блюда\n"
            "• 🥗 салаты и закуски\n"
            "• 🍰 десерты и выпечку\n"
            "• 🍜 блюда разных кухонь\n"
            "• ✨ shorts с рецептами\n\n"

            "📹 Новые видео выходят регулярно 😭\n\n"

            "Подписывайтесь и готовьте вкусно вместе с нами 👇"
        )

        bot.send_message(
            call.message.chat.id,
            text,
            reply_markup=markup
        )

    elif call.data == "tiktok":

        markup = types.InlineKeyboardMarkup()

        back_btn = types.InlineKeyboardButton(
        "⬅️ Назад",
        callback_data="main_menu"
        )

        tiktok_btn = types.InlineKeyboardButton(
            "🎵 Открыть TikTok",
            url="https://www.tiktok.com/@berekefood_01?_r=1&_t=ZS-96Xt3QjjNDT"
        )

        markup.add(tiktok_btn)
        markup.add(back_btn)

        text = (
            "🎵 TikTok Bereke Food — место, "
            "где вкусная еда оживает 👀🍳\n\n"

            "Здесь мы:\n"
            "• 🍜 показываем горячие блюда\n"
            "• 📹 публикуем короткие ролики\n"
            "• ✨ делимся процессом готовки\n"
            "• 📦 принимаем заказы\n"
            "• 🍲 показываем домашнюю кухню\n\n"

            "🔥 Новые видео выходят регулярно.\n\n"

            "Подписывайтесь и смотрите вкусный контент 👇"
        )

        bot.send_message(
            call.message.chat.id,
            text,
            reply_markup=markup
        )

    elif call.data == "about":

        text = (
            "👩‍🍳 Bereke Food Production — это "
            "уютный мир домашней кухни, вкусных блюд "
            "и атмосферного food-контента 👀🍳\n\n"

            "Мы:\n"
            "• 🍲 готовим горячие домашние блюда\n"
            "• 📦 принимаем заказы на еду\n"
            "• 📹 снимаем рецепты для YouTube\n"
            "• 🎵 публикуем короткие ролики в TikTok\n"
            "• ✨ показываем процесс приготовления шаг за шагом\n\n"

            "Наша особенность — простые и вкусные рецепты, "
            "которые легко повторить дома 😭\n\n"

            "В Bereke Food Production вы найдёте:\n"
            "• 🍜 блюда разных кухонь\n"
            "• 🥗 салаты и закуски\n"
            "• 🍰 выпечку и десерты\n"
            "• 🍳 идеи для завтрака, обеда и ужина\n\n"

            "Мы стараемся делать контент "
            "уютным, аппетитным и по-настоящему домашним 👀🔥\n\n"

            "📹 Новые видео и рецепты выходят регулярно.\n\n"

            "Спасибо, что вы с Bereke Food ❤️"
        )

        markup = types.InlineKeyboardMarkup()

        back_btn = types.InlineKeyboardButton(
        "⬅️ Назад",
        callback_data="main_menu"
        )

        markup.add(back_btn)

        bot.send_message(
            call.message.chat.id,
            text,
            reply_markup=markup
        )

    elif call.data == "facts":

     facts = [
          {
            "text": "🔥 Одно из видео Bereke Food уже набрало более 15 000 просмотров 😭",
            "button": "👀 Проверить",
            "url": "https://youtu.be/wMgaK1p9vtY?si=WMP_zZzTFU1biqAY"
          },

          {
            "text": "🎵 Некоторые ролики Bereke Food уже начинают попадать в рекомендации TikTok 👀",
            "button": "🎵 Смотреть TikTok",
            "url": "https://www.tiktok.com/@berekefood_01?_r=1&_t=ZS-96Xt3QjjNDT"
          },

          {
            "text": "📹 Shorts Bereke Food постепенно набирают популярность 😭",
            "button": "🔥 Открыть Shorts",
            "url": "https://youtube.com/shorts/5vz0ts291HE?si=bMhl-TiHmwBGbigh"
          },

          {
            "text": "🍳 На канале уже собралась целая коллекция вкусных shorts 👀",
            "button": "📺 Смотреть Shorts",
            "url": "https://youtube.com/playlist?list=PLzptMwXQ7xF2L3-r5MFPtUoDHozfVLVbK&si=IooPOv8MWERb-tSu"
          },

          {
            "text": "🔥 Bereke Food постепенно превращается в полноценный food-проект 😭",
            "button": "📺 Перейти на канал",
            "url": "https://youtube.com/@bereke_food?si=Bnhi00ffcTrXrpPk"
          },

          {
             "text": "😳 Некоторые блюда переснимаются несколько раз ради идеального кадра 👀",
            "button": "🍳 Смотреть видео",
            "url": "https://youtu.be/gG6zB5xjxW4?si=gJ7FWJuS6HWfE95q"
          },

          {
            "text": "🍲 На канале можно найти идеи для домашнего меню на каждый день 😭",
            "button": "🍜 Смотреть рецепты",
            "url": "https://youtube.com/playlist?list=PLzptMwXQ7xF0b3hiTWdYrTKEHavv6gLvY&si=GY4wUZ1dMX4vkblX"
          },

          {
            "text": "🌍 Bereke Food показывает блюда разных кухонь мира в домашнем стиле 👀",
            "button": "🍜 Открыть плейлист",
            "url": "https://youtube.com/playlist?list=PLzptMwXQ7xF2aayOPLJXAkRvpGvX1gGYH&si=dqxFRY_JrgMKFiTc"
          },

          {
            "text": "👩‍🍳 Главная цель Bereke Food — простые и понятные рецепты для каждого 😭",
            "button": "📺 Смотреть канал",
            "url": "https://youtube.com/@bereke_food?si=Bnhi00ffcTrXrpPk"
          },

          {
            "text": "✨ Каждое видео создаётся с атмосферой домашнего уюта и настоящей кухни 👀🍳",
            "button": "❤️ Открыть канал",
            "url": "https://youtube.com/@bereke_food?si=Bnhi00ffcTrXrpPk"
          }
     ]

     fact = random.choice(facts)

     markup = types.InlineKeyboardMarkup()

     back_btn = types.InlineKeyboardButton(
    "⬅️ Назад",
    callback_data="main_menu"
)

     btn = types.InlineKeyboardButton(
       fact["button"],
       url=fact["url"]
     )

     markup.add(btn)
     markup.add(back_btn)


     bot.send_message(
       call.message.chat.id,
       f"📊 Факт о канале:\n\n{fact['text']}",
       reply_markup=markup
     )
    
    elif call.data == "what_cook":

        food = random.choice(today_foods)

        text = (
            f"{food['title']}\n\n"
            f"{food['text']}"
        )

        markup = types.InlineKeyboardMarkup()

        back_btn = types.InlineKeyboardButton(
    "⬅️ Назад",
    callback_data="main_menu"
)

        video_btn = types.InlineKeyboardButton(
            "🎥 Посмотреть рецепт",
            url=food["video"]
        )

        markup.add(video_btn)
        markup.add(back_btn)

        bot.send_photo(
            call.message.chat.id,
            food["photo"],
            caption=text,
            reply_markup=markup
        )


    elif call.data == "order":

        text = (
            "📦 Оформление заказов Bereke Food 👀🍳\n\n"

            "🇰🇿 Заказы принимаются только по Казахстану.\n"
            "📍 Доставка доступна по городу Астана.\n\n"

            "🚚 Бесплатная доставка по району Жагалау "
            "действует только при заказе "
            "от 3 порций горячих блюд 👀\n\n"

            "💸 Доставка по другим районам города — платная.\n\n"

            "🍲 Чтобы оформить заказ, напишите сюда 👇\n\n"

            "@v4ntyx"
        )

        markup = types.InlineKeyboardMarkup()

        back_btn = types.InlineKeyboardButton(
         "⬅️ Назад",
         callback_data="main_menu"
        )

        markup.add(back_btn)

        bot.send_message(
            call.message.chat.id,
            text,
            reply_markup=markup

        )


    elif call.data == "main_menu":

        bot.send_message(
            call.message.chat.id,
            "🍳 Главное меню",
            reply_markup=main_menu()
        )

@bot.message_handler(commands=['send'])
def send_all(message):

    if message.chat.id != ADMIN_ID:
        return

    text = message.text.replace("/send ", "")

    for user_id in users:
        try:
            bot.send_message(user_id, text)
        except:
            pass

    bot.send_message(message.chat.id, "✅ Рассылка отправлена!")

print("Bereke Food bot запущен 👀")
bot.infinity_polling()