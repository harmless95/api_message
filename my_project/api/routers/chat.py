import logging
from typing import Annotated, List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from api.CRUD.chat_crud import (
    get_chat_by_id,
    get_all_chats,
    create_new_chat,
    chat_by_id,
)
from api.CRUD.message_crud import create_new_message
from core.model import helper_db
from core.schemes.chat_schema import Chat as ChatSchema, CreateChat, ReadChat
from core.schemes.create_message import ReadMessageChat
from core.schemes.message_schema import ReadMessage

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chats", tags=["Chat"])


@router.get(
    "/{id}",
    response_model=ReadChat,
    status_code=status.HTTP_200_OK,
)
async def get_chat(
    session: Annotated[AsyncSession, Depends(helper_db.get_session)],
    id: int,
) -> ReadChat:
    logger.info("Start router get chat")
    result = await get_chat_by_id(
        session=session,
        id=id,
    )
    return result


@router.get(
    "/",
    response_model=List[ChatSchema],
    status_code=status.HTTP_200_OK,
)
async def get_all(
    session: Annotated[AsyncSession, Depends(helper_db.get_session)],
) -> List[ChatSchema]:
    logger.info("Start router get all chat")
    result = await get_all_chats(session=session)
    return [ChatSchema.model_validate(chat) for chat in result]


@router.post(
    "/",
    response_model=ChatSchema,
    status_code=status.HTTP_201_CREATED,
)
async def create_chat(
    session: Annotated[AsyncSession, Depends(helper_db.get_session)],
    data: CreateChat,
) -> ChatSchema:
    logger.info("Router started, create chat")
    result = await create_new_chat(
        session=session,
        data=data,
    )
    return ChatSchema.model_validate(result)


@router.post(
    "/{id}/messages/",
    response_model=ReadMessageChat,
    status_code=status.HTTP_201_CREATED,
)
async def create_message(
    session: Annotated[AsyncSession, Depends(helper_db.get_session)],
    id: int,
    data_message: ReadMessage,
) -> ReadMessageChat:
    logger.info("Router started, creating a chat message.")
    chat = await chat_by_id(session=session, id=id)
    message = await create_new_message(
        session=session,
        data_message=data_message,
        chat=chat,
    )
    shema_chat = ChatSchema.model_validate(chat)
    result = ReadMessageChat(
        id=message.id,
        text=message.text,
        created_at=message.created_at,
        chat=shema_chat,
    )
    return result


@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_chat(
    session: Annotated[AsyncSession, Depends(helper_db.get_session)], id: int
) -> None:
    logger.info("The router is running, all messages and chat are deleted.")
    chat = await chat_by_id(session=session, id=id)
    await session.delete(chat)
    await session.commit()
