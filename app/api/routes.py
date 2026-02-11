from fastapi import APIRouter

router = APIRouter()

@router.get("/projects")
def get_projects():
    sample_projects = [
        {"id": 1, "name": "Portfolio Website", "description": "My personal portfolio"},
        {"id": 2, "name": "Mini Payroll API", "description": "A PH payroll demo"}
    ]
    return {"projects": sample_projects}
