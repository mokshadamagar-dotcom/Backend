from fastapi import HTTPException, status
from app.core.database import get_database
from app.core.security import get_password_hash, verify_password
from app.models.user import UserDB
from app.schemas.user_schema import UserCreate
from datetime import datetime
from typing import Optional

async def register_user(user_in: UserCreate) -> dict:
    db = get_database()
    if db is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database connection not initialized"
        )
    
    # Check if email exists
    existing_email = await db["users"].find_one({"email": user_in.email})
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user with this email already exists."
        )
        
    # Check if username exists
    existing_username = await db["users"].find_one({"username": user_in.username})
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user with this username already exists."
        )
        
    # Hash password
    hashed_password = get_password_hash(user_in.password)
    
    # Create DB user doc
    user_db = UserDB(
        username=user_in.username,
        email=user_in.email,
        hashed_password=hashed_password,
        role=user_in.role,
        total_score=0,
        created_at=datetime.utcnow()
    )
    
    user_dict = user_db.model_dump()
    result = await db["users"].insert_one(user_dict)
    
    # Set the inserted _id
    user_dict["_id"] = result.inserted_id
    return user_dict

async def authenticate_user(username_or_email: str, password: str) -> Optional[dict]:
    db = get_database()
    if db is None:
        return None
    # Support login by email or username
    user = await db["users"].find_one({
        "$or": [
            {"email": username_or_email},
            {"username": username_or_email}
        ]
    })
    if not user:
        return None
    if not verify_password(password, user["hashed_password"]):
        return None
    return user
