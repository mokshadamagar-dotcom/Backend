"""
Models package - exports all database models
"""

from app.models.user import User, StudentProfile, TeacherProfile, ParentProfile
from app.models.quiz import Quiz, Question, UserQuizAttempt, UserAnswer
from app.models.badge import Badge, UserBadge
from app.models.leaderboard import Leaderboard, UserProgress

# Export all models for easy import
__all__ = [
    "User",
    "StudentProfile",
    "TeacherProfile", 
    "ParentProfile",
    "Quiz",
    "Question",
    "UserQuizAttempt",
    "UserAnswer",
    "Badge",
    "UserBadge",
    "Leaderboard",
    "UserProgress",
]