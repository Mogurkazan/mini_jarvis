from fastapi import FastAPI
from app.api import calendar, planner

app = FastAPI(title="Mini Jarvis", version="0.1")

app.include_router(calendar.router)
app.include_router(planner.router)
