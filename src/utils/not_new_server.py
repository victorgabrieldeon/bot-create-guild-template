import asyncio
from datetime import datetime, timedelta
import discord


def not_new_server(interaction: discord.Interaction) -> bool:
    if interaction.guild is None:
        return False

    is_new_server = interaction.guild.created_at > datetime.now(
        interaction.guild.created_at.tzinfo
    ) - timedelta(days=15)

    if is_new_server:
        asyncio.create_task(
            interaction.response.send_message(
                content="Este servidor foi criado recentemente."
            )
        )
        return False

    return True
