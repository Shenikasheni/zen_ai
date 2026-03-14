from sqlmodel import Session
from generi_dal import GenericDal
from schema import UserSchema


class UserDal(GenericDal[UserSchema]):
    def __init__(self,  db:Session):
        super().__init__(UserSchema, db)
    
    
    