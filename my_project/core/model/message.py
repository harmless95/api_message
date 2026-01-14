from typing import TYPE_CHECKING
from datetime import datetime, timezone
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String, TIMESTAMP

from core.model import Base
from core.model.mixins import IdPrKey

if TYPE_CHECKING:
    from .chat import Chat


class Message(Base, IdPrKey):
    chat_id: Mapped[int] = mapped_column(ForeignKey("chats.id"))
    text: Mapped[str] = mapped_column(String(5000), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    chat: Mapped["Chat"] = relationship("Chat", back_populates="list_message")
