from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserResponse(BaseModel):

    id: int
    username: str
    email: str
    phone_number: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

class UserMessageResponse(BaseModel):
    
    status_code: int
    message: str
    data: Optional[UserResponse] = None

class UserResponseList(BaseModel):

    status_code: int
    message: str
    data: list[UserResponse]
