from fastapi import APIRouter,Depends
from typing import Optional
from starlette import status
from  models.common_model import ResponseTo
from models.user_modal import UserRequestModel,UserResponseModel
from dals.user_dal import UserDal
from dal_depends_config import get_user_dal
from database import get_password_hash


UserController=APIRouter()

@UserController.post(
    "/",
    tags=["User Management"],
    status_code=status.HTTP_201_CREATED,
    response_model=ResponseTo[Optional[UserResponseModel]]
    
)
def register_user(
    user_request:UserRequestModel,
    user_dal:UserDal=Depends(get_user_dal)
)->ResponseTo[Optional[UserRequestModel]]:
    """Register user"""
    
    try:
        user_request.password=get_password_hash(user_request.password)
        user=user_dal.add(UserRequestModel.model_dump())
        return ResponseTo(
            message="Registeration Successfull",
            status=status.HTTP_201_CREATED,
            response=user
        )
    except Exception as e :
        return ResponseTo(
            message=str(e),
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            response=None
        )
        