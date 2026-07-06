from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.quiz_schema import QuizCreate, QuizResponse, QuizAttemptCreate, QuizAttemptResponse
from app.services.quiz_service import create_quiz, get_quizzes, get_quiz_by_id, submit_quiz
from app.utils.token import get_current_user, get_current_admin
from app.models.badge import BadgeResponse
from pydantic import BaseModel
from typing import List

router = APIRouter(prefix="/quizzes", tags=["Quizzes"])

class QuizSubmissionResult(BaseModel):
    attempt: QuizAttemptResponse
    newly_awarded_badges: List[BadgeResponse]

@router.post("/", response_model=QuizResponse, status_code=status.HTTP_201_CREATED)
async def create_new_quiz(quiz_in: QuizCreate, current_admin: dict = Depends(get_current_admin)):
    quiz = await create_quiz(quiz_in, str(current_admin["_id"]))
    return quiz

@router.get("/", response_model=List[QuizResponse])
async def list_quizzes(current_user: dict = Depends(get_current_user)):
    quizzes = await get_quizzes()
    return quizzes

@router.get("/{quiz_id}", response_model=QuizResponse)
async def get_quiz(quiz_id: str, current_user: dict = Depends(get_current_user)):
    quiz = await get_quiz_by_id(quiz_id)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    return quiz

@router.post("/{quiz_id}/submit", response_model=QuizSubmissionResult)
async def submit_answers(
    quiz_id: str,
    attempt_in: QuizAttemptCreate,
    current_user: dict = Depends(get_current_user)
):
    attempt, badges = await submit_quiz(str(current_user["_id"]), quiz_id, attempt_in)
    return QuizSubmissionResult(attempt=attempt, newly_awarded_badges=badges)
