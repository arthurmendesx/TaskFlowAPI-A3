from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Prioridade(str, Enum):
    baixa = "baixa"
    media = "media"
    alta = "alta"


class TaskCreate(BaseModel):
    """Corpo usado em POST (criação) e PUT (substituição completa)."""

    titulo: str = Field(..., max_length=100, examples=["Estudar para a prova"])
    descricao: str | None = Field(None, examples=["Revisar FastAPI e status HTTP"])
    prioridade: Prioridade = Prioridade.media
    categoria: str | None = Field(None, max_length=50, examples=["faculdade"])
    concluida: bool = False

    @field_validator("titulo")
    @classmethod
    def titulo_nao_vazio(cls, valor: str) -> str:
        valor = valor.strip()
        if not valor:
            raise ValueError("O título não pode ser vazio")
        return valor


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descricao: str | None
    prioridade: Prioridade
    categoria: str | None
    concluida: bool
    criada_em: datetime
