from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):

    user_id: int
    name: str
    email: EmailStr
    password: str
    phone: str
    role: str


class UserUpdate(BaseModel):

    name: str
    email: EmailStr
    phone: str
    role: str