import discord as d
from discord.ext import commands

from src.components.button.confirm_create_server import ConfirmCreateServerButton
from src.utils.is_guild_owner import is_guild_owner
from src.service import CreateServerDto
from src.utils.not_new_server import not_new_server


class CreateGuildCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        super().__init__()
        self.bot = bot

    group = d.app_commands.Group(
        name="criar", description="Comandos para criar servidores"
    )

    @group.command(name="servidor")
    async def create_guild(
        self,
        interaction: d.Interaction,
        tema: str,
        divisoria_canais: str | None = None,
        divisoria_categorias: str | None = None,
        usar_emoji: bool = False,
    ):
        await interaction.response.defer()

        if not interaction.guild:
            await interaction.edit_original_response(
                content="Este comando pode ser usado apenas em servidores."
            )
            return

        if not_new_server(interaction):
            await interaction.edit_original_response(
                content="Este servidor foi criado recentemente."
            )
            return

        if not is_guild_owner(interaction):
            await interaction.edit_original_response(
                content="Você não é o dono do servidor."
            )
            return

        view = d.ui.LayoutView()

        view.add_item(
            d.ui.Container(
                d.ui.Section(
                    d.ui.TextDisplay(
                        content=(
                            "AVISO: Este comando irá criar um servidor com as configurações fornecidas.\n"
                            "E apagar os canais existentes no servidor.\n"
                            f"Tema: {tema}\n"
                            f"Divisória de Canais: {divisoria_canais}\n"
                            f"Divisória de Categorias: {divisoria_categorias}\n"
                            f"Usar emojis: {usar_emoji}"
                        )
                    ),
                    accessory=ConfirmCreateServerButton(
                        user_id_owner=interaction.user.id,
                        create_server_dto=CreateServerDto(
                            tema=tema,
                            divisorias_canais=divisoria_canais,
                            divisorias_categorias=divisoria_categorias,
                            usar_emoji=usar_emoji,
                        ),
                    ),
                )
            )
        )

        await interaction.edit_original_response(
            view=view,
        )


async def setup(
    bot: commands.Bot,
):
    await bot.add_cog(CreateGuildCog(bot))
