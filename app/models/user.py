from pydantic import BaseModel, Field
from typing import Literal

class UserProfile(BaseModel):
    name: str
    age: int = Field(..., gt=0, lt=120)
    weight_kg: float = Field(..., gt=30, lt=300)
    height_cm: float = Field(..., gt=100, lt=250)
    sex: Literal['male', 'female']
    activity_level: Literal['sedentary', 'light', 'moderate', 'active', 'very_active']
    goal: Literal['weight_loss', 'muscle_gain', 'maintenance']
