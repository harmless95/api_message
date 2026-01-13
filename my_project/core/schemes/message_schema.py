from typing import Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict

from .chat_schema import Chat, UpdateChat, CreateChat


class Message(BaseModel):
    id: int
    text: str
    created_at: datetime
    chat: Optional["Chat"]

    model_config = ConfigDict(from_attributes=True)


class UpdateMessage(BaseModel):
    text: str | None = None
    created_at: datetime | None = None
    chat: Optional["UpdateChat"] | None = None

    model_config = ConfigDict(from_attributes=True)


class CreateMessage(BaseModel):
    text: str
    created_at: datetime
    chat: Optional["CreateChat"]

    model_config = ConfigDict(from_attributes=True)
