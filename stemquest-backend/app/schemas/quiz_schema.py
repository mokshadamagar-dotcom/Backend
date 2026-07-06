from pydantic import BaseModel, Field, BeforeValidator
from typing import Annotated, List
from datetime import datetime

PyObjectId = Annotated[str, BeforeValidator(str)]

class QuestionBase(BaseModel):
    question_text: str
    options: List[str]
    correct_option_index: int
    points: int = 10

class QuizBase(BaseModel):
    title: str
    description: str
    questions: List[QuestionBase]

class QuizCreate(QuizBase):
    pass

class QuizResponse(QuizBase):
    id: PyObjectId = Field(alias="_id")
    created_by: str
    created_at: datetime

    class Config:
        populate_by_name = True

class QuizAttemptCreate(BaseModel):
    answers: List[int]  # List of chosen option indices matching the question list order

class QuizAttemptResponse(BaseModel):
    id: PyObjectId = Field(alias="_id")
    user_id: str
    quiz_id: str
    score: int
    max_score: int
    answers: List[int]
    completed_at: datetime

    class Config:
        populate_by_name = True
