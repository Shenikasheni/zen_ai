
from database import get_session
from fastapi import Depends
from sqlmodel import Session
from dals.user_dal import UserDal
from dals.conversation_dal import ConversationDal
from dals.message_dal import MessageDal


def get_user_dal(db:Session=Depends(get_session))->UserDal:
    return UserDal(db)

def get_conversation_dal(db:Session=Depends(get_session))->ConversationDal:
    return ConversationDal(db)

def get_message_dal(db:Session=Depends(get_session))->MessageDal:
    return MessageDal(db)