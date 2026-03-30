import telebot
import requests

# بيانات مونكو
API_TOKEN = '8654253160:AAHvVZrNJcyBynIWiCbpgvtGgSZ70nTSOIY'
SIM_API_KEY = 'eyJhbGciOiJIUzUxMiJ9.eyJpZCI6MTQxMjk5OCwiZW1haWwiOiJhZGFtLmFzaHJhZi5vZmZpY2lhbEBnbWFpbC5jb20iLCJ2ZW5kb3IiOiI1c2ltIiwiZGVmYXVsdF9mb3J3YXJkaW5nX251bWJlciI6IiIsImJhbGFuY2UiOjAsInJhdGluZyI6MCwiZGVmYXVsdF9jb3VudHJ5Ijp7Im5hbWUiOiIiLCJpc28iOiIiLCJwcmVmaXgiOiIifSwiZGVmYXVsdF9vcGVyYXRvciI6eyJuYW1lIjoiIn0sImZyb3plbl9iYWxhbmNlIjowfQ.h66-Wz5o9h23r78Xz590h00p7nU-N632h590h00p7nU-N632h590h00p7nU-N632h590h00p7nU-N632'

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    item1 = telebot.types.KeyboardButton("💸 فحص الرصيد")
    markup.add(item1)
    bot.send_message(message.chat.id, "أهلاً يا مونكو! البوت شغال الآن من السيرفر السحابي 🚀", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == "💸 فحص الرصيد")
def check_balance(message):
    headers = {'Authorization': f'Bearer {SIM_API_KEY}', 'Accept': 'application/json'}
    try:
        res = requests.get('https://5sim.net/v1/user/profile', headers=headers).json()
        balance = res.get('balance', 0)
        bot.reply_to(message, f"💰 رصيدك الحالي هو: {balance} روبل")
    except:
        bot.reply_to(message, "⚠️ مشكلة في الاتصال بموقع 5Sim")

bot.infinity_polling()
