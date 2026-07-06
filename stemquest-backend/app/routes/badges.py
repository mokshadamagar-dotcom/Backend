"""
Badge models - defines Badge and UserBadge
"""

# pyrefly: ignore [missing-import]
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import relationship
# pyrefly: ignore [missing-import]
from sqlalchemy.sql import func

from app.core.database import Base


class Badge(Base):
    """
    Badge model - stores available badges in the system
    """
    __tablename__ = "badges"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String(50), nullable=False)  # Learning, Achievement, Special
    icon_url = Column(String(255), nullable=True)
    
    # Requirements to earn the badge
    requirement_type = Column(String(50), nullable=False)  # xp, quizzes, streak, etc.
    requirement_value = Column(Integer, nullable=False)  # XP amount, quiz count, etc.
    
    # Rarity and value
    rarity = Column(String(50), default="common")  # common, rare, epic, legendary
    xp_bonus = Column(Integer, default=0)  # Bonus XP when earned
    
    # Metadata
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user_badges = relationship("UserBadge", back_populates="badge")
    
    def __repr__(self):
        return f"<Badge(id={self.id}, name='{self.name}')>"


class UserBadge(Base):
    """
    User Badge model - tracks which badges each user has earned
    """
    __tablename__ = "user_badges"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    badge_id = Column(Integer, ForeignKey("badges.id"), nullable=False)
    
    earned_at = Column(DateTime(timezone=True), server_default=func.now())
    is_equipped = Column(Boolean, default=False)  # If user has equipped this badge
    
    # Relationships
    user = relationship("User", back_populates="badges")
    badge = relationship("Badge", back_populates="user_badges")
    
    def __repr__(self):
        return f"<UserBadge(id={self.id}, user_id={self.user_id}, badge_id={self.badge_id})>"