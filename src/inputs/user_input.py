from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserCreateInput(BaseModel):

    username: str
    email: str
    first_name: str
    last_name: str
    address: str
    phone_number: str

class UserUpdateInput(BaseModel):

    first_name: Optional[str] = None
    last_name: Optional[str] = None
    address: Optional[str] = None
    phone_number: Optional[str] = None
    