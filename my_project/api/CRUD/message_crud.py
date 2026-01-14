import logging
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.model import Message, Chat
from core.schemes.message_schema import ReadMessage

logger = logging.getLogger(__name__)


async def get_message_by_id_chat(
    session: AsyncSession,
    id: int,
    limit: int = 20,
) -> Sequence[Message]:
    logger.info("Search for a chat and its last 20 messages.")
    stmt_msg = (
        select(Message)
        .where(Message.chat_id == id)
        .order_by(Message.created_at.desc())
        .limit(limit=limit)
    )
    result = await session.scalars(stmt_msg)
    messages = result.all()
    return messages


async def create_new_message(
    session: AsyncSession,
    data_message: ReadMessage,
    chat: Chat,
) -> Message:
    logger.info("Created messages.")
    message = Message(
        chat_id=chat.id,
        text=data_message.text,
    )
    session.add(message)
    await session.commit()
    await session.refresh(message)
    return message
