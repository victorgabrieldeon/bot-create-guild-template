from pydantic_ai.models import google

from pydantic_ai.providers.google import GoogleProvider
from pydantic_ai.agent import Agent
from src.config import config
from src.dto.create_server import Servidor, ChannelType
import discord as d
from pydantic import BaseModel


class CreateServerDto(BaseModel):
    tema: str
    divisorias_canais: str | None = None
    divisorias_categorias: str | None = None
    usar_emoji: bool = False


class CreateServerService:
    def __init__(self):
        self._ia_model = google.GoogleModel(
            model_name="gemini-2.0-flash",
            provider=GoogleProvider(api_key=config.GOOGLE_API_KEY),
        )
        self._agent = Agent(
            model=self._ia_model,
            system_prompt="""
            Voce é um agent para criar servidores no discord.
            O usuario vai te fornecer o tema do servidor.
            Voce deve criar categorias e canais com o tema fornecido,
            caso o usuario não forneca um tema valido, vc de ve retornar None.
            """,
            output_type=Servidor | None,
        )

    async def create_server(
        self,
        guild: d.Guild,
        dto: CreateServerDto,
    ):
        response = await self._agent.run(
            f"""
        Você é um criador profissional de servidores de Discord, especializado em design bonito, organizado e temático.

        Crie a estrutura completa de um servidor com o tema: **{dto.tema}**.

        Regras de criação:
        - Crie categorias bem organizadas e coerentes com o tema.
        - Crie canais úteis, relevantes e atraentes.
        - Se {dto.usar_emoji} for "True", escolha emojis esteticamente bonitos e relevantes ao tema.
        - Evite canais vazios ou sem propósito; tudo deve parecer profissional.
        - O design deve ser chamativo, bonito e com estética moderna de servidores grandes.
        
        IMPORTANTE:
        - os nomes de categoria/canais não devem ter decorações emojis ou separadores.

        Ao final, apresente tudo em **formato organizadinho**, como:

        Se quiser, adicione pequenos detalhes extras que deixem o servidor mais premium.

        """
        )

        if response.output is None:
            return False

        await self.exclude_all_channels(guild)
        await self.create_channels(guild, response.output, dto)

        return True

    async def create_channels(
        self,
        guild: d.Guild,
        servidor: Servidor,
        create_dto: CreateServerDto,
    ):
        for categoria in servidor.categorias:
            categoria.separador = create_dto.divisorias_categorias or ""

            created_category = await guild.create_category(
                name=categoria.get_category_name(),
            )
            for canal in categoria.canais:
                canal.separador = create_dto.divisorias_canais or ""

                if canal.tipo == ChannelType.TEXT:
                    await created_category.create_text_channel(
                        name=canal.get_channel_name(),
                    )

                elif canal.tipo == ChannelType.VOICE:
                    await created_category.create_voice_channel(
                        name=canal.get_channel_name(),
                    )

    async def exclude_all_channels(
        self,
        guild: d.Guild,
    ):
        for categoria in guild.categories:
            for canal in categoria.channels:
                await canal.delete()
            await categoria.delete()
