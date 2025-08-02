import json
from datetime import date
from pathlib import Path
from app.models.planner import MealEntry, WorkoutEntry

NUTRITION_DB = Path("data/nutrition_log.json")
TRAINING_DB = Path("data/training_log.json")

NUTRITION_DB.parent.mkdir(exist_ok=True)

def _load_json(path: Path):
    if path.exists():
        with path.open("r") as f:
            return json.load(f)
    return []

def _save_json(path: Path, data):
    with path.open("w") as f:
        json.dump(data, f, indent=2, default=str)

def add_meal(entry: MealEntry):
    data = _load_json(NUTRITION_DB)
    data.append(entry.dict())
    _save_json(NUTRITION_DB, data)

def get_nutrition_by_date(day: date):
    data = _load_json(NUTRITION_DB)
    entries = [e for e in data if e["date"] == str(day)]

    summary = {"kcal": 0, "protein": 0, "carbs": 0, "fat": 0}
    for e in entries:
        for item in e["items"]:
            summary["kcal"] += item["kcal"]
            summary["protein"] += item["protein"]
            summary["carbs"] += item["carbs"]
            summary["fat"] += item["fat"]
    return summary

def add_workout(entry: WorkoutEntry):
    data = _load_json(TRAINING_DB)
    data.append(entry.dict())
    _save_json(TRAINING_DB, data)

def get_workouts_by_date(day: date):
    data = _load_json(TRAINING_DB)
    return [e for e in data if e["date"] == str(day)]
