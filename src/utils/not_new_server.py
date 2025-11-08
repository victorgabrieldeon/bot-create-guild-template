from datetime import datetime, timedelta
import discord


def not_new_server(interaction: discord.Interaction) -> bool:
    if interaction.guild is None:
        return False

    return interaction.guild.created_at > datetime.now(
        interaction.guild.created_at.tzinfo
    ) - timedelta(days=15)
