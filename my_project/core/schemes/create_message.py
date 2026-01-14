from typing import Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict

from .chat_schema import Chat


class ReadMessageChat(BaseModel):
    id: int
    text: str
    created_at: datetime
    chat: Optional["Chat"]

    model_config = ConfigDict(from_attributes=True)
