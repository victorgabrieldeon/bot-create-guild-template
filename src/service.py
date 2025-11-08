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
        - Separam-se categorias usando divisórias: {dto.divisorias_canais or "sem divisórias"}: caso seja definido os nomes das categorias devem ser assim <divisoria> <nome da categoria>.
        - Separam-se canais usando divisórias: {dto.divisorias_categorias or "sem divisórias"}: caso seja definido os nomes do canais devem ser assim <divisoria> <nome do canal>.
        - Usar emojis nos nomes dos canais: {dto.usar_emoji}. Se "True", escolha emojis esteticamente bonitos e relevantes ao tema.
        - Evite canais vazios ou sem propósito; tudo deve parecer profissional.
        - O design deve ser chamativo, bonito e com estética moderna de servidores grandes.

        Ao final, apresente tudo em **formato organizadinho**, como:

        [NOME DA CATEGORIA]
        - #{dto.divisorias_canais or ""} canal-1
        - #{dto.divisorias_canais or ""} canal-2

        Se quiser, adicione pequenos detalhes extras que deixem o servidor mais premium.

        Responda apenas com a estrutura do servidor, sem explicações adicionais.
        """
        )

        if response.output is None:
            return False

        await self.exclude_all_channels(guild)
        await self.create_channels(guild, response.output)

        return True

    async def create_channels(
        self,
        guild: d.Guild,
        servidor: Servidor,
    ):
        for categoria in servidor.categorias:
            created_category = await guild.create_category(
                name=categoria.nome,
            )
            for canal in categoria.canais:
                if canal.tipo == ChannelType.TEXT:
                    await created_category.create_text_channel(
                        name=canal.nome,
                    )

                elif canal.tipo == ChannelType.VOICE:
                    await created_category.create_voice_channel(
                        name=canal.nome,
                    )

    async def exclude_all_channels(
        self,
        guild: d.Guild,
    ):
        for categoria in guild.categories:
            for canal in categoria.channels:
                await canal.delete()
            await categoria.delete()
