import os
import telebot
from telebot import types
from flask import Flask, request
import qrcode
import requests
import io

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# ---------- KEYBOARD ----------
def main_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🚀 বট চালু করো", callback_data="start"),
        types.InlineKeyboardButton("🎬 YouTube ভিডিও", callback_data="ytvideo"),
        types.InlineKeyboardButton("🎵 MP3 গান", callback_data="ytaudio"),
        types.InlineKeyboardButton("🤖 AI এর সাথে কথা", callback_data="aichat"),
        types.InlineKeyboardButton("✍️ ছন্দমালা", callback_data="poem"),
        types.InlineKeyboardButton("🖼️ Background Remove", callback_data="photoedit"),
        types.InlineKeyboardButton("🎞️ ছবি থেকে ভিডিও", callback_data="photovideo"),
        types.InlineKeyboardButton("📷 QR Code বানাও", callback_data="qrcode"),
        types.InlineKeyboardButton("📸 Insta Reel", callback_data="insta"),
        types.InlineKeyboardButton("🌦️ আবহাওয়া", callback_data="weather"),
        types.InlineKeyboardButton("🌐 Translate", callback_data="translate"),
    )
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "👋 Hey Boss! Ami Shanu's Magic 🪄\nKi korba bolo?", reply_markup=main_keyboard())

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    chat_id = call.message.chat.id
    data = call.data
    if data == "start":
        bot.send_message(chat_id, "Bot Active Boss! 🔥", reply_markup=main_keyboard())
    elif data == "ytvideo":
        bot.send_message(chat_id, "🎬 YouTube video link dao.")
    elif data == "ytaudio":
        bot.send_message(chat_id, "🎵 YouTube gaan er link dao.")
    elif data == "aichat":
        bot.send_message(chat_id, "🤖 Bolo boss, ki janba?")
    elif data == "poem":
        bot.send_message(chat_id, "✍️ Raat joto govir hoy, tara toto jole\nMon kharap holeo, Shakil vai haste jane! 😎")
    elif data == "photoedit":
        bot.send_message(chat_id, "🖼️ Ekta chobi pathao.")
    elif data == "photovideo":
        bot.send_message(chat_id, "🎞️ Ekta chobi pathao.")
    elif data == "qrcode":
        bot.send_message(chat_id, "📷 QR er jonno link ba lekha dao.")
    elif data == "insta":
        bot.send_message(chat_id, "📸 Insta Reel er link dao.")
    elif data == "weather":
        bot.send_message(chat_id, "🌦️ Kon jayga? Jemon: Dhaka")
    elif data == "translate":
        bot.send_message(chat_id, "🌐 Ki translate korba?")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, f"🤖 Tumi bolso: {message.text}", reply_markup=main_keyboard())

# ---------- VERCEL WEBHOOK ----------
@app.route('/', methods=['POST'])
def webhook():
    bot.process_new_updates([telebot.types.Update.de_json(request.stream.read().decode("utf-8"))])
    return "ok", 200

@app.route('/')
def home():
    return "Bot Active Boss!"
