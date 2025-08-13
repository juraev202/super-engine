from datetime import datetime
from typing import Optional

from pydantic import BaseModel
class UserCreate(BaseModel):
    name: str
    surname: Optional[str] = None
    username: str
    email: str
    password: str
    birthday: Optional[str] = None
    city: Optional[str] = None