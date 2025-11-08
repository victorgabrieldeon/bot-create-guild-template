from typing import Any
from discord import ui
import discord as d

from src.service import CreateServerDto, CreateServerService


class ConfirmCreateServerButton(ui.Button[Any]):
    def __init__(
        self,
        user_id_owner: int,
        create_server_dto: CreateServerDto,
    ):
        super().__init__(
            label="Confirmar",
            style=d.ButtonStyle.success,
        )
        self.user_id_owner = user_id_owner
        self.create_server_dto = create_server_dto
        self.create_server_service = CreateServerService()

    async def callback(self, interaction: d.Interaction[Any]) -> Any:
        await interaction.response.defer(thinking=True)

        if interaction.user.id != self.user_id_owner:
            await interaction.edit_original_response(
                content="Você não é o dono do servidor.", view=None
            )
            return

        if not interaction.guild:
            await interaction.edit_original_response(
                content="Este comando pode ser usado apenas em servidores.", view=None
            )
            return

        await interaction.edit_original_response(
            content="Confirmando criação do servidor...", view=None
        )

        try:
            await self.create_server_service.create_server(
                interaction.guild,
                self.create_server_dto,
            )
        except Exception as e:
            print(e)
            await interaction.edit_original_response(
                content="Erro ao criar servidor.", view=None
            )
