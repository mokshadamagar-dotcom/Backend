"""
Quiz models - defines Quiz, Question, UserQuizAttempt, UserAnswer
"""

# pyrefly: ignore [missing-import]
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Float, Boolean, JSON
# pyrefly: ignore [missing-import]
from sqlalchemy.orm import relationship
# pyrefly: ignore [missing-import]
from sqlalchemy.sql import func

from app.core.database import Base


class Quiz(Base):
    """
    Quiz model - stores quiz information
    """
    __tablename__ = "quizzes"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    subject = Column(String(100), nullable=False)  # Math, Science, Coding, Engineering
    difficulty_level = Column(String(50), nullable=False)  # Beginner, Intermediate, Advanced
    topic = Column(String(100), nullable=False)
    
    # Quiz Settings
    total_questions = Column(Integer, default=0)
    passing_score = Column(Integer, default=50)  # Percentage
    time_limit_minutes = Column(Integer, nullable=True)
    
    # Gamification
    xp_reward = Column(Integer, default=10)
    coin_reward = Column(Integer, default=5)
    
    # Metadata
    created_by_teacher_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    is_active = Column(Boolean, default=True)
    is_featured = Column(Boolean, default=False)
    
    # Relationships
    questions = relationship("Question", back_populates="quiz", cascade="all, delete-orphan")
    attempts = relationship("UserQuizAttempt", back_populates="quiz")
    
    def __repr__(self):
        return f"<Quiz(id={self.id}, title='{self.title}', subject='{self.subject}')>"


class Question(Base):
    """
    Question model - stores questions for quizzes
    """
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    
    question_text = Column(Text, nullable=False)
    question_type = Column(String(50), default="multiple_choice")  # multiple_choice, true_false, fill_blank
    options = Column(JSON, nullable=True)  # JSON array of options
    correct_answer = Column(String(255), nullable=False)
    explanation = Column(Text, nullable=True)
    hint = Column(Text, nullable=True)
    
    # Difficulty
    difficulty = Column(String(50), default="medium")  # easy, medium, hard
    xp_points = Column(Integer, default=5)
    
    # Order in quiz
    order_number = Column(Integer, default=0)
    
    # Relationships
    quiz = relationship("Quiz", back_populates="questions")
    user_answers = relationship("UserAnswer", back_populates="question")
    
    def __repr__(self):
        return f"<Question(id={self.id}, quiz_id={self.quiz_id})>"


class UserQuizAttempt(Base):
    """
    User Quiz Attempt model - tracks each attempt of a quiz by a user
    """
    __tablename__ = "user_quiz_attempts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    
    # Attempt Details
    start_time = Column(DateTime(timezone=True), server_default=func.now())
    end_time = Column(DateTime(timezone=True), nullable=True)
    time_spent_seconds = Column(Integer, default=0)
    
    # Results
    score = Column(Float, default=0)  # Percentage
    correct_answers_count = Column(Integer, default=0)
    wrong_answers_count = Column(Integer, default=0)
    
    # Gamification
    xp_earned = Column(Integer, default=0)
    coins_earned = Column(Integer, default=0)
    
    # Status
    is_completed = Column(Boolean, default=False)
    is_passed = Column(Boolean, default=False)
    
    # Relationships
    user = relationship("User", back_populates="quiz_attempts")
    quiz = relationship("Quiz", back_populates="attempts")
    user_answers = relationship("UserAnswer", back_populates="attempt")
    
    def __repr__(self):
        return f"<UserQuizAttempt(id={self.id}, user_id={self.user_id}, quiz_id={self.quiz_id})>"


class UserAnswer(Base):
    """
    User Answer model - stores individual answers for each question in a quiz attempt
    """
    __tablename__ = "user_answers"
    
    id = Column(Integer, primary_key=True, index=True)
    attempt_id = Column(Integer, ForeignKey("user_quiz_attempts.id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    
    user_answer = Column(String(255), nullable=True)
    is_correct = Column(Boolean, default=False)
    time_taken_seconds = Column(Float, default=0)
    
    # Relationships
    attempt = relationship("UserQuizAttempt", back_populates="user_answers")
    question = relationship("Question", back_populates="user_answers")
    
    def __repr__(self):
        return f"<UserAnswer(id={self.id}, attempt_id={self.attempt_id}, question_id={self.question_id})>"