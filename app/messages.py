from fastapi import APIRouter, HTTPException, status

from app.models.messages import Message, MessageCreate, MessageUpdate
from app.tools import get_index, next_id


router = APIRouter()

# Простая "база данных" в памяти для хранения сообщений
messages_db: list[Message] = [Message(id=0, content="First post in FastAPI")]


# Эндпоинт для получения списка сообщений
@router.get("/messages", response_model=list[Message], tags=["messages"])
async def list_messages() -> list[Message]:
    return messages_db


# Эндпоинт для получения одного сообщения
@router.get("/messages/{message_id}", response_model=Message, tags=["messages"])
async def get_message(message_id: int) -> Message:
    message = next((msg for msg in messages_db if msg.id == message_id), None)

    if message is None:
        raise HTTPException(status_code=404, detail="Message not found")

    return message


# Эндпоинт для создания сообщения
@router.post("/messages", response_model=Message, tags=["messages"])
async def create_message(payload: MessageCreate) -> Message:
    new_message = Message(id=next_id(messages_db), content=payload.content)
    messages_db.append(new_message)
    return new_message


# Эндпоинт для частичного обновления сообщения
@router.patch("/messages/{message_id}", response_model=Message, tags=["messages"])
async def update_message(message_id: int, payload: MessageUpdate) -> Message:
    idx = get_index(message_id, messages_db)

    if idx < 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")

    if payload.content is not None:
        messages_db[idx].content = payload.content

    return messages_db[idx]


# Эндпоинт для полной замены сообщения
@router.put("/messages/{message_id}", response_model=Message, tags=["messages"])
async def replace_message(message_id: int, payload: MessageCreate) -> Message:
    idx = get_index(message_id, messages_db)

    if idx < 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")

    update_msg = Message(id=message_id, content=payload.content)
    messages_db[idx] = update_msg
    return update_msg


# Эндпоинт для удаления сообщения
@router.delete("/messages/{message_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["messages"])
async def delete_message(message_id: int) -> None:
    idx = get_index(message_id, messages_db)

    if idx < 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")

    messages_db.pop(idx)
