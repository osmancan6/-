import telebot
from telebot import types
import os

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("🛍️ Тарифы")
    btn2 = types.KeyboardButton("📦 Мои заказы")
    btn3 = types.KeyboardButton("ℹ️ Информация")
    btn4 = types.KeyboardButton("📞 Оператор")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id,
                     "👋 Привет! Я твой бот-магазин VIPVPN. Выбери нужную функцию ниже:",
                     reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def menu(message):
    if message.text == "🛍️ Тарифы":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        btn0 = types.KeyboardButton("✅ 10 дней - 249₽")  # тариф 10 дней
        btn1 = types.KeyboardButton("✅ 1 месяц - 799₽")
        btn2 = types.KeyboardButton("✅ 3 месяца - 1999₽")
        btn3 = types.KeyboardButton("✅ 6 месяцев - 3099₽")
        btn4 = types.KeyboardButton("🔙 Назад")
        markup.add(btn0, btn1, btn2, btn3, btn4)
        bot.send_message(message.chat.id, "Выберите тариф:", reply_markup=markup)

    elif message.text == "📦 Мои заказы":
        bot.send_message(message.chat.id, "📦 Здесь будет список ваших заказов (пример).")

    elif message.text == "ℹ️ Информация":
        bot.send_message(message.chat.id, "ℹ️ Это бот для покупки тарифов VIPVPN.")

    elif message.text == "📞 Оператор":
        bot.send_message(message.chat.id, "📞 Свяжитесь с оператором: @vipvpnoperator")

    elif message.text in ["✅ 10 дней - 249₽", "✅ 1 месяц - 799₽", "✅ 3 месяца - 1999₽", "✅ 6 месяцев - 3099₽"]:
        tariff = message.text.replace("✅ ", "")
        markup = types.InlineKeyboardMarkup()
        buy_btn = types.InlineKeyboardButton(text="💳 Купить", callback_data=f"buy_{tariff}")
        markup.add(buy_btn)
        bot.send_message(message.chat.id, f"Вы выбрали тариф: {tariff}", reply_markup=markup)

    elif message.text == "🔙 Назад":
        welcome(message)
    else:
        bot.send_message(message.chat.id, "Выберите одну из кнопок ниже 👇")

@bot.callback_query_handler(func=lambda call: call.data.startswith("buy_"))
def handle_buy(call):
    tariff = call.data.replace("buy_", "")
    bot.send_message(call.message.chat.id, f"Вы выбрали {tariff} для покупки.\nСвяжитесь с оператором: @vipvpnoperator")

bot.polling(none_stop=True)
