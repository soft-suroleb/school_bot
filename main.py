from dotenv import load_dotenv

from app import App
from bots.telegram import TelegramBot
from bots.vk import VKBot

load_dotenv()

if __name__ == '__main__':
    app = App(bots=[TelegramBot, VKBot])
    app.run()
