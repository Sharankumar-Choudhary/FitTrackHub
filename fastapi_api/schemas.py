from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserRegister(BaseModel):

    name: str

    email: EmailStr

    password: str


class UserLogin(BaseModel):

    email: EmailStr

    password: str

class ReservationCreate(BaseModel):

    class_id: int