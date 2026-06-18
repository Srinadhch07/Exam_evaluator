from fastapi import APIRouter
from app.schemas.v2.project_schema import ProjectCreate
from app.services.project_service import create_project

router = APIRouter()

@router.post("/projects")
async def create_project_api(project: ProjectCreate):

    result = await create_project(project)

    return {
        "status": True,
        "data": result
    }