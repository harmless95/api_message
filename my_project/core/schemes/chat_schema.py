from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field
from .message_schema import ReadMessage


class Chat(BaseModel):
    id: int
    title: str = Field(
        min_length=1,
        max_length=200,
    )
    created_at: datetime

    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)


class CreateChat(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=200,
    )

    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)


class ReadChat(BaseModel):
    id: int
    title: str = Field(
        min_length=1,
        max_length=200,
    )
    created_at: datetime
    list_message: List[Optional["ReadMessage"]]

    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)
