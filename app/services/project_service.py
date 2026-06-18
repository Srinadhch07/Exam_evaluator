from datetime import datetime
from bson import ObjectId
from app.config.database import projects_collection, milestones_collection


async def create_project(project):

    project_data = {
        "student_id": project.student_id,
        "professional_id": project.professional_id,
        "title": project.title,
        "total_price": project.total_price,
        "status": "active",
        "created_at": datetime.utcnow()
    }

    result = await projects_collection.insert_one(project_data)

    project_id = str(result.inserted_id)

    milestone_price = project.total_price // 3

    milestones = [
        {
            "project_id": project_id,
            "title": "Frontend Development",
            "order": 1,
            "amount": milestone_price,
            "status": "pending",
            "created_at": datetime.utcnow()
        },
        {
            "project_id": project_id,
            "title": "Backend Development",
            "order": 2,
            "amount": milestone_price,
            "status": "locked",
            "created_at": datetime.utcnow()
        },
        {
            "project_id": project_id,
            "title": "Integration & Final Delivery",
            "order": 3,
            "amount": milestone_price,
            "status": "locked",
            "created_at": datetime.utcnow()
        }
    ]

    await milestones_collection.insert_many(milestones)

    return {
        "project_id": project_id,
        "message": "Project created with 3 milestones"
    }