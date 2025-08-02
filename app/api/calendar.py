from fastapi import APIRouter

router = APIRouter(prefix="/calendar", tags=["Calendar"])

@router.get("/")
def get_events():
    return {"message": "Aquí irán los eventos del calendario"}
