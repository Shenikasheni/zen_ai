from sqlmodel import SQLModel,Field
import uuid
from pydantic import EmailStr


class UserSchema(SQLModel,table=True):
    __tablename__="user"
    
    id:uuid.UUID=Field(primary_key=True,default_factory=uuid.uuid4(),unique=True,index=True)
    email:EmailStr=Field(unique=True,nullable=False,index=True)
    password:str=Field(nullable=False)
    is_active:bool=Field(nullable=False,default=False)
    
class ConversationSchema(SQLModel,table=True):
    __tablename__="conversation"
      
    id:uuid.UUID=Field(primary_key=True,default_factory=uuid.uuid4(),unique=True,index=True)
    user_id:uuid.UUID=Field(foreign_key="user.id",nullable=False)
    is_active:bool=Field(nullable=False,default=True)
    
    
class Message(SQLModel,table=True):
    __tablename__="message" 
      
    id:uuid.UUID=Field(primary_key=True,default_factory=uuid.uuid4(),unique=True,index=True)
    conversation_id :uuid.UUID=Field(foreign_key="conversation.id",nullable=False)
    role:str=Field(nullable=False)
    content:str=Field(nullable=False)
    is_active:bool=Field(nullable=False,default=True)
    