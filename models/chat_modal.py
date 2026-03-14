from pydantic import BaseModel
import uuid

class ChatRequestModal(BaseModel):
    message:str
    conversation_id:uuid.UUID