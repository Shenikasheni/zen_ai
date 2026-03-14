from pydantic import BaseModel
from pydantic import EmailStr
import uuid

class UserRequestModel(BaseModel):
     email:EmailStr
     password:str
     
class UserResponseModel(BaseModel):
    id:uuid.UUID
    email:EmailStr
    is_active:bool
