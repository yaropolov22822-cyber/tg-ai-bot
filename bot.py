import telebot

TOKEN = "8118068604:AAEVXWqy5n3h_JmXr7wkNsXU7ponWuudE"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я работаю 🤖")

bot.infinity_polling()
