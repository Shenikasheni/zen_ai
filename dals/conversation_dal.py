from sqlmodel import Session
from schema import ConversationSchema
from generi_dal import GenericDal

class ConversationDal(GenericDal[ConversationSchema]):
    def __init__(self, db:Session):
        super().__init__(ConversationSchema, db)