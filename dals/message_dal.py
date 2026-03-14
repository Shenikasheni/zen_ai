from sqlmodel import Session
from generi_dal import GenericDal
from schema import Message

class MessageDal(GenericDal[Message]):
    def __init__(self,  db:Session):
        super().__init__(Message, db)