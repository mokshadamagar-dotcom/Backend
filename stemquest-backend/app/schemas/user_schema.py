from pydantic import BaseModel, Field, BeforeValidator, EmailStr
from typing import Annotated, Optional
from datetime import datetime

# Convert MongoDB ObjectId to str
PyObjectId = Annotated[str, BeforeValidator(str)]

class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: str = "student"  # 'student' or 'admin'

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[str] = None

class UserResponse(UserBase):
    id: PyObjectId = Field(alias="_id")
    total_score: int = 0
    created_at: datetime

    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "id": "603d6d53d4e0e0a5c4e85764",
                "username": "johndoe",
                "email": "johndoe@example.com",
                "role": "student",
                "total_score": 100,
                "created_at": "2026-07-05T12:00:00"
            }
        }
