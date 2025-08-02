from fastapi import APIRouter
from datetime import date
from app.models.planner import MealEntry, WorkoutEntry
from app.core import planner

router = APIRouter(prefix="/planner", tags=["Planner"])

@router.post("/nutrition")
def log_meal(entry: MealEntry):
    planner.add_meal(entry)
    return {"status": "OK", "message": "Comida guardada"}

@router.get("/nutrition/{day}")
def get_nutrition(day: date):
    resumen = planner.get_nutrition_by_date(day)
    return resumen

@router.post("/training")
def log_workout(entry: WorkoutEntry):
    planner.add_workout(entry)
    return {"status": "OK", "message": "Entrenamiento guardado"}

@router.get("/training/{day}")
def get_workouts(day: date):
    return planner.get_workouts_by_date(day)
