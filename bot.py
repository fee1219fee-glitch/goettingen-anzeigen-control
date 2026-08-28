import os
import time
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = os.environ["BOT_TOKEN"]
WEEK = 7 * 24 * 60 * 60

# Сюда позже добавим Telegram ID тех людей,
# которым можно публиковать только раз в неделю
LIMITED_USERS = set()

last_post = {}

async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.effective_user:
        return

    user_id = update.effective_user.id

    if user_id not in LIMITED_USERS:
        return

    now = time.time()
    previous = last_post.get(user_id)

    if previous and now - previous < WEEK:
        await update.message.delete()
        return

    last_post[user_id] = now

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.ALL & ~filters.COMMAND, check_message)
)

app.run_polling()
