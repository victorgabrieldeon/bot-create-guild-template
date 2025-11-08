import discord
from discord.ext import commands
from logging import getLogger
import os

_logger = getLogger(__name__)


class BotServer(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=discord.Intents.all())

    async def setup_hook(self) -> None:
        for file in os.listdir("./src/cogs"):
            if file.endswith(".py"):
                await self.load_extension(f"src.cogs.{file[:-3]}")
                _logger.info(f"Loaded extension: {file[:-3]}")
        await self.tree.sync()

    async def on_ready(self) -> None:
        print(f"Bot {self.user} is ready")
