from typing import Optional

from pydantic import BaseModel


# Модель Pydantic для создания нового сообщения
class MessageCreate(BaseModel):
    content: str


# Модель Pydantic для частичного обновления сообщения
class MessageUpdate(BaseModel):
    content: Optional[str] = None


# Модель Pydantic для представления сообщения в ответах API
class Message(BaseModel):
    id: int
    content: str
