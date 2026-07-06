from datetime import datetime
from pydantic import BaseModel, Field

class UserDB(BaseModel):
    username: str
    email: str
    hashed_password: str
    role: str = "student"
    total_score: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
