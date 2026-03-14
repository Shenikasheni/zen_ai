from fastapi import APIRouter
from models.common_model import ResponseTo
from models.chat_modal import ChatRequestModal
from starlette import status


ChatController=APIRouter(prefix="chat")

@ChatController.post(
    "",
    status_code=status.HTTP_201_CREATED,
    tags=["Chat Managemnet"]
)
def send_chat(
    request:ChatRequestModal,
    
):
    pass