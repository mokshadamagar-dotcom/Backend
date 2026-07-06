"""
Leaderboard models - defines Leaderboard and UserProgress
"""

# pyrefly: ignore [missing-import]
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Text, Boolean, JSON
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import relationship
# pyrefly: ignore [missing-import]
from sqlalchemy.sql import func

from app.core.database import Base


class Leaderboard(Base):
    """
    Leaderboard model - tracks user rankings
    """
    __tablename__ = "leaderboards"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("student_profiles.id"), unique=True, nullable=False)
    
    # Rankings
    global_rank = Column(Integer, default=0)
    subject_ranks = Column(JSON, nullable=True)  # JSON: {"Math": 5, "Science": 3}
    weekly_rank = Column(Integer, default=0)
    monthly_rank = Column(Integer, default=0)
    
    # Stats
    total_xp = Column(Integer, default=0)
    total_quizzes_completed = Column(Integer, default=0)
    average_score = Column(Float, default=0)
    
    # Last updated
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    student = relationship("StudentProfile", back_populates="leaderboard_entry")
    
    def __repr__(self):
        return f"<Leaderboard(id={self.id}, student_id={self.student_id}, global_rank={self.global_rank})>"


class UserProgress(Base):
    """
    User Progress model - tracks detailed learning progress
    """
    __tablename__ = "user_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    student_profile_id = Column(Integer, ForeignKey("student_profiles.id"), unique=True, nullable=True)
    
    # Subject Progress (Stored as JSON)
    subject_progress = Column(JSON, nullable=True)  # {"Math": 75%, "Science": 60%}
    topic_progress = Column(JSON, nullable=True)  # {"Algebra": 80%, "Geometry": 50%}
    
    # Level Progress
    current_level = Column(Integer, default=1)
    total_lessons_completed = Column(Integer, default=0)
    total_challenges_completed = Column(Integer, default=0)
    
    # Learning Streak
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)
    streak_history = Column(JSON, nullable=True)  # Weekly streak data
    
    # Time Tracking
    total_learning_time = Column(Integer, default=0)  # In minutes
    last_learning_date = Column(DateTime(timezone=True), nullable=True)
    
    # Achievements
    achievements = Column(JSON, nullable=True)  # List of earned achievements
    next_milestone = Column(Text, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="progress")
    student = relationship("StudentProfile", back_populates="progress")
    
    def __repr__(self):
        return f"<UserProgress(id={self.id}, user_id={self.user_id})>"