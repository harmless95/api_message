from typing import List
from datetime import datetime
from pydantic import BaseModel, ConfigDict

from .message_schema import Message, UpdateMessage


class Chat(BaseModel):
    id: int
    title: str
    created_at: datetime
    list_message: List["Message"] = []

    model_config = ConfigDict(from_attributes=True)


class UpdateChat(BaseModel):
    title: str | None = None
    created_at: datetime | None = None
    list_message: List["UpdateMessage"] | None = None

    model_config = ConfigDict(from_attributes=True)


class CreateChat(BaseModel):
    title: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
