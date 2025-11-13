import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters

from bots.base import BaseBot

class TelegramBot(BaseBot):
    def __init__(self):
        self.token = os.getenv('TG_TOKEN')

    def run(self):
        async def echo(update: Update, context):
            await update.message.reply_text(update.message.text)

        app = Application.builder().token(self.token).build()
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
        print("Telegram bot started!")
        app.run_polling()
