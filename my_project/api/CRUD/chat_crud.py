import functools
import logging
from typing import Sequence

from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from sqlalchemy import select
from starlette import status

from api.CRUD.message_crud import get_message_by_id_chat
from core.model import Chat
from core.schemes.chat_schema import CreateChat, ReadChat
from core.schemes.message_schema import ReadMessage

logger = logging.getLogger(__name__)


def handle_db_exceptions(func):
    @functools.wraps(func)
    async def running_func(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except SQLAlchemyError as ex:
            logger.error("SQLAlchemyError: %s", ex)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error receiving data",
            )
        except HTTPException:
            raise
        except Exception as ex:
            logger.error("Error: %s", ex)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Unexpected error occurred",
            )

    return running_func


@handle_db_exceptions
async def chat_by_id(
    session: AsyncSession,
    id: int,
) -> Chat:
    stmt = select(Chat).options(selectinload(Chat.list_message)).where(Chat.id == id)
    chat = await session.scalar(stmt)
    if not chat:
        logger.warning("Not found by ID: %s", id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Chat {id} not found"
        )
    return chat


@handle_db_exceptions
async def get_chat_by_id(
    session: AsyncSession,
    id: int,
) -> ReadChat:
    logger.info("Getting chat by id.")
    chat = await chat_by_id(session=session, id=id)
    list_message = await get_message_by_id_chat(session=session, id=id)
    list_message = [ReadMessage.model_validate(message) for message in list_message]
    chat_result = ReadChat(
        id=id, title=chat.title, created_at=chat.created_at, list_message=list_message
    )
    return chat_result


@handle_db_exceptions
async def get_all_chats(session: AsyncSession) -> Sequence[Chat]:
    stmt = select(Chat).order_by(Chat.id)
    result = await session.scalars(stmt)
    chats = result.all()
    return chats


@handle_db_exceptions
async def create_new_chat(session: AsyncSession, data: CreateChat) -> Chat:
    logger.info("Get all chats.")
    stmt = select(Chat).where(Chat.title == data.title)
    chat = await session.scalar(stmt)
    if chat:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A chat with this name already exists.",
        )
    chat = Chat(title=data.title)
    session.add(chat)
    await session.commit()
    await session.refresh(chat)
    return chat
