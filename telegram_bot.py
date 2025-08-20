import os
from telegram import Bot
from telegram.ext import Updater, CommandHandler

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_ID = os.environ.get("CHANNEL_ID")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not set!")

if not CHANNEL_ID:
    raise ValueError("CHANNEL_ID not set!")

bot = Bot(token=BOT_TOKEN)
updater = Updater(BOT_TOKEN, use_context=True)
dp = updater.dispatcher

def start(update, context):
    update.message.reply_text("✅ Boti është online!")

def post(update, context):
    if context.args:
        message = " ".join(context.args)
        bot.send_message(chat_id=CHANNEL_ID, text=message)
        update.message.reply_text("📨 Mesazhi u postua!")
    else:
        update.message.reply_text("⚠️ Përdorimi: /post <mesazhi>")

dp.add_handler(CommandHandler("start", start))
dp.add_handler(CommandHandler("post", post))

if __name__ == "__main__":
    updater.start_polling()
    updater.idle()
