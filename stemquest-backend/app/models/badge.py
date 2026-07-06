from datetime import datetime
from pydantic import BaseModel, Field, BeforeValidator
from typing import Annotated

PyObjectId = Annotated[str, BeforeValidator(str)]

class BadgeDB(BaseModel):
    name: str
    description: str
    icon_url: str
    criteria_type: str  # 'first_quiz', 'perfect_score', 'total_score_milestone'
    criteria_value: int = 0

class BadgeResponse(BadgeDB):
    id: PyObjectId = Field(alias="_id")

    class Config:
        populate_by_name = True

class UserBadgeDB(BaseModel):
    user_id: str
    badge_id: str
    earned_at: datetime = Field(default_factory=datetime.utcnow)

class UserBadgeResponse(BaseModel):
    id: PyObjectId = Field(alias="_id")
    user_id: str
    badge_id: str
    earned_at: datetime

    class Config:
        populate_by_name = True
