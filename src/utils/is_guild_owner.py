import discord as d


def is_guild_owner(interaction: d.Interaction):
    if interaction.guild is None:
        print("Guild is None")
        return False

    if interaction.user.id == interaction.guild.owner_id:
        return True

    print("User is not the owner of the guild")
    print(interaction.user.id)
    print(interaction.guild.owner_id)

    return False
