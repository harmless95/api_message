from datetime import datetime, timezone
from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, TIMESTAMP

from core.model import Base
from core.model.mixins import IdPrKey

if TYPE_CHECKING:
    from .message import Message


class Chat(Base, IdPrKey):
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    list_message: Mapped[list["Message"]] = relationship(
        "Message",
        back_populates="chat",
        cascade="all, delete",
        single_parent=True,
    )
