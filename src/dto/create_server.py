from pydantic import BaseModel
from enum import StrEnum


class ChannelType(StrEnum):
    TEXT = "text"
    VOICE = "voice"


class Canal(BaseModel):
    nome: str
    tipo: ChannelType = ChannelType.TEXT


class Categoria(BaseModel):
    nome: str
    canais: list[Canal] = []


class Servidor(BaseModel):
    categorias: list[Categoria] = []
