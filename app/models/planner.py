from pydantic import BaseModel, Field
from typing import List, Literal
from datetime import date

class MealItem(BaseModel):
    name: str
    kcal: int
    protein: float
    carbs: float
    fat: float

class MealEntry(BaseModel):
    date: date
    meal_type: Literal["desayuno", "comida", "cena", "snack"]
    items: List[MealItem]

class WorkoutEntry(BaseModel):
    date: date
    type: str
    duration_min: int
    intensity: Literal["baja", "media", "alta"]
    notes: str = ""
