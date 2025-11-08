from src.app.bot import BotServer
from src.config import config

if __name__ == "__main__":
    bot = BotServer()
    bot.run(config.BOT_TOKEN)
