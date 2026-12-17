import os
import threading

import telebot
from flask import Flask


TOKEN = os.environ.get("TELEGRAM_TOKEN")
if not TOKEN:
    raise RuntimeError("TELEGRAM_TOKEN is not set")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)


@app.route("/")
def health():
    return "Bot is running"


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Я бот для входа в Nova. Напиши /code чтобы получить код.",
    )


@bot.message_handler(commands=["code"])
def send_code(message):
    bot.send_message(message.chat.id, "Твой код: 123456")


def run_bot():
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
