from pydantic import BaseModel
from typing import TypeVar,Optional

T=TypeVar("T")
class ResponseTo(BaseModel[T]):
    message:str
    status:int
    response:Optional[T]