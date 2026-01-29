from pydantic import BaseModel
from typing import Optional
from datetime import date

class UserCreate(BaseModel):
    first_name: str
    last_name: Optional[str] = None
    email: str
    password_hash: str

class UserRead(BaseModel):
    id: int
    first_name: str
    last_name: Optional[str]
    email: str
    class Config:
        orm_mode = True
