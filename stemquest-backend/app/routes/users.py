from fastapi import APIRouter, Depends
from app.schemas.user_schema import UserResponse
from app.utils.token import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserResponse)
async def read_user_me(current_user: dict = Depends(get_current_user)):
    return current_user
