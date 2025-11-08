from pydantic import BaseModel
from enum import StrEnum


class ChannelType(StrEnum):
    TEXT = "text"
    VOICE = "voice"


class Canal(BaseModel):
    nome: str
    separador: str = ""
    emoji: str | None
    tipo: ChannelType = ChannelType.TEXT

    def get_channel_name(self):
        return f"{self.emoji or ''}{self.separador or ''}{self.nome}"


class Categoria(BaseModel):
    nome: str
    separador: str = ""
    emoji: str | None = None
    canais: list[Canal] = []

    def get_category_name(self):
        return f"{self.emoji or ''}{self.separador or ''}{self.nome}"


class Servidor(BaseModel):
    categorias: list[Categoria] = []
