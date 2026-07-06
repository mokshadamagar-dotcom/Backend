from fastapi import HTTPException, status
from app.core.database import get_database
from app.models.quiz import QuizDB, QuizAttemptDB, QuestionDB
from app.models.badge import UserBadgeDB, BadgeDB
from app.schemas.quiz_schema import QuizCreate, QuizAttemptCreate
from bson import ObjectId
from datetime import datetime
from typing import List, Optional, Tuple

async def ensure_default_badges():
    """Ensure that default badges exist in the database."""
    db = get_database()
    if db is None:
        return
    
    default_badges = [
        {
            "name": "First Steps",
            "description": "Awarded for completing your first quiz attempt!",
            "icon_url": "https://img.icons8.com/color/96/first-place-ribbon.png",
            "criteria_type": "first_quiz",
            "criteria_value": 0
        },
        {
            "name": "Perfectionist",
            "description": "Awarded for achieving a 100% score on a quiz!",
            "icon_url": "https://img.icons8.com/color/96/bullseye.png",
            "criteria_type": "perfect_score",
            "criteria_value": 0
        },
        {
            "name": "STEM Scholar",
            "description": "Awarded for accumulating 50 total points!",
            "icon_url": "https://img.icons8.com/color/96/graduation-cap.png",
            "criteria_type": "total_score_milestone",
            "criteria_value": 50
        }
    ]
    
    for badge in default_badges:
        await db["badges"].update_one(
            {"name": badge["name"]},
            {"$setOnInsert": badge},
            upsert=True
        )

async def create_quiz(quiz_in: QuizCreate, creator_id: str) -> dict:
    db = get_database()
    if db is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database connection not initialized"
        )
    
    questions = [
        QuestionDB(
            question_text=q.question_text,
            options=q.options,
            correct_option_index=q.correct_option_index,
            points=q.points
        ) for q in quiz_in.questions
    ]
    
    quiz_db = QuizDB(
        title=quiz_in.title,
        description=quiz_in.description,
        questions=questions,
        created_by=creator_id,
        created_at=datetime.utcnow()
    )
    
    quiz_dict = quiz_db.model_dump()
    result = await db["quizzes"].insert_one(quiz_dict)
    quiz_dict["_id"] = result.inserted_id
    return quiz_dict

async def get_quizzes() -> List[dict]:
    db = get_database()
    if db is None:
        return []
    cursor = db["quizzes"].find({})
    return await cursor.to_list(length=100)

async def get_quiz_by_id(quiz_id: str) -> Optional[dict]:
    db = get_database()
    if db is None:
        return None
    try:
        return await db["quizzes"].find_one({"_id": ObjectId(quiz_id)})
    except Exception:
        return None

async def check_and_award_badges(user_id: str, attempt_score: int, max_score: int, user_total_score: int) -> List[dict]:
    """Check for newly earned badges and award them to the user."""
    db = get_database()
    if db is None:
        return []
    
    await ensure_default_badges()
    
    awarded_badges = []
    
    # 1. Check for "First Steps" (first quiz attempt)
    first_badge = await db["badges"].find_one({"criteria_type": "first_quiz"})
    if first_badge:
        badge_id_str = str(first_badge["_id"])
        # Check if already earned
        already_earned = await db["user_badges"].find_one({"user_id": user_id, "badge_id": badge_id_str})
        if not already_earned:
            user_badge = UserBadgeDB(user_id=user_id, badge_id=badge_id_str, earned_at=datetime.utcnow())
            await db["user_badges"].insert_one(user_badge.model_dump())
            awarded_badges.append(first_badge)
            
    # 2. Check for "Perfectionist" (100% score)
    if attempt_score == max_score and max_score > 0:
        perf_badge = await db["badges"].find_one({"criteria_type": "perfect_score"})
        if perf_badge:
            badge_id_str = str(perf_badge["_id"])
            already_earned = await db["user_badges"].find_one({"user_id": user_id, "badge_id": badge_id_str})
            if not already_earned:
                user_badge = UserBadgeDB(user_id=user_id, badge_id=badge_id_str, earned_at=datetime.utcnow())
                await db["user_badges"].insert_one(user_badge.model_dump())
                awarded_badges.append(perf_badge)
                
    # 3. Check for "STEM Scholar" (milestone total score)
    scholar_badge = await db["badges"].find_one({"criteria_type": "total_score_milestone", "criteria_value": {"$lte": user_total_score}})
    if scholar_badge:
        badge_id_str = str(scholar_badge["_id"])
        already_earned = await db["user_badges"].find_one({"user_id": user_id, "badge_id": badge_id_str})
        if not already_earned:
            user_badge = UserBadgeDB(user_id=user_id, badge_id=badge_id_str, earned_at=datetime.utcnow())
            await db["user_badges"].insert_one(user_badge.model_dump())
            awarded_badges.append(scholar_badge)
            
    return awarded_badges

async def submit_quiz(user_id: str, quiz_id: str, attempt_in: QuizAttemptCreate) -> Tuple[dict, List[dict]]:
    db = get_database()
    if db is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database connection not initialized"
        )
    
    quiz = await get_quiz_by_id(quiz_id)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
        
    questions = quiz.get("questions", [])
    if len(attempt_in.answers) != len(questions):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid answers length. Expected {len(questions)}, got {len(attempt_in.answers)}."
        )
        
    # Calculate score
    score = 0
    max_score = 0
    for i, question in enumerate(questions):
        q_points = question.get("points", 10)
        max_score += q_points
        if attempt_in.answers[i] == question.get("correct_option_index"):
            score += q_points
            
    # Create attempt document
    attempt_db = QuizAttemptDB(
        user_id=user_id,
        quiz_id=quiz_id,
        score=score,
        max_score=max_score,
        answers=attempt_in.answers,
        completed_at=datetime.utcnow()
    )
    
    attempt_dict = attempt_db.model_dump()
    result = await db["attempts"].insert_one(attempt_dict)
    attempt_dict["_id"] = result.inserted_id
    
    # Update user's total score
    user = await db["users"].find_one({"_id": ObjectId(user_id)})
    current_total = user.get("total_score", 0) if user else 0
    new_total = current_total + score
    await db["users"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"total_score": new_total}}
    )
    
    # Award badges if criteria met
    newly_awarded_badges = await check_and_award_badges(user_id, score, max_score, new_total)
    
    return attempt_dict, newly_awarded_badges
