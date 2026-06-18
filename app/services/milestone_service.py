from bson import ObjectId
from app.config.database import milestones_collection

async def start_milestone(milestone_id):
    milestone = await milestones_collection.find_one( {"_id": ObjectId(milestone_id)})
    if milestone["status"] != "funded":
        return {"error": "Milestone not funded"}
    await milestones_collection.update_one(
        {"_id": ObjectId(milestone_id)},
        {"$set": {"status": "in_progress"}}
    )
    return {"message": "Milestone work started"}

async def submit_milestone(milestone_id):
    milestone = await milestones_collection.find_one( {"_id": ObjectId(milestone_id)})
    
    if milestone["status"] != "in_progress":
        return {"error": "Milestone not in progress"}

    await milestones_collection.update_one(
        {"_id": ObjectId(milestone_id)},
        {"$set": {"status": "submitted"}}
    )
    return {"message": "Work submitted for review"}


async def approve_milestone(milestone_id):
    milestone = await milestones_collection.find_one(
        {"_id": ObjectId(milestone_id)}
    )
    if milestone["status"] != "submitted":
        return {"error": "Milestone not submitted"}

    await milestones_collection.update_one(
        {"_id": ObjectId(milestone_id)},
        {"$set": {"status": "approved"}}
    )

    return {"message": "Milestone approved"}