import asyncio
import discord as d


def is_guild_owner(interaction: d.Interaction):
    if interaction.guild is None:
        print("Guild is None")
        return False

    if interaction.user.id == interaction.guild.owner_id:
        return True

    asyncio.create_task(
        interaction.response.send_message(content="Você não é o dono do servidor.")
    )
    return False
