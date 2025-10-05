from app.models.messages import Message


# Функция для генерации следующего ID
def next_id(messages_db: list[Message]) -> int:
    return max((msg.id for msg in messages_db), default=-1) + 1


# Вспомогательная функция для получения индекса сообщения по ID
def get_index(message_id: int, messages_db: list[Message]) -> int:
    for i, msg in enumerate(messages_db):
        if msg.id == message_id:
            return i
    return -1
