from fastapi import APIRouter
from app.data.projects import projects

router = APIRouter()

@router.get("/projects")
def get_projects():
    return {"projects": projects}
