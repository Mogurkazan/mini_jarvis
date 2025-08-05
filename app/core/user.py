import json
from pathlib import Path
from app.models.user import UserProfile


PROFILE_PATH = Path("data/user_profile.json")

def save_user_profile(profile: UserProfile):
    PROFILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(PROFILE_PATH, "w") as f:
        json.dump(profile.dict(), f, indent=4)

def load_user_profile() -> UserProfile:
    if not PROFILE_PATH.exists():
        raise FileNotFoundError("User profile not found.")
    with open(PROFILE_PATH) as f:
        data = json.load(f)
    return UserProfile(**data)
