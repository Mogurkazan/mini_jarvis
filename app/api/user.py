from fastapi import APIRouter, HTTPException
from app.models.user import UserProfile

from app.core.user import save_user_profile, load_user_profile

router = APIRouter(prefix="/user", tags=["user"])

@router.post("/", response_model=UserProfile)
def create_or_update_user(profile: UserProfile):
    save_user_profile(profile)
    return profile

@router.get("/", response_model=UserProfile)
def get_user_profile():
    try:
        return load_user_profile()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="User profile not found.")
