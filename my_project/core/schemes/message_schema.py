from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class Message(BaseModel):
    id: int
    text: str = Field(
        min_length=1,
        max_length=5000,
    )
    created_at: datetime

    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)


class ReadMessage(BaseModel):
    text: str = Field(
        min_length=1,
        max_length=5000,
    )

    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)
