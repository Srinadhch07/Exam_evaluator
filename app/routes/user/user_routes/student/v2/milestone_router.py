from fastapi import APIRouter
from app.services.milestone_service import ( start_milestone, submit_milestone, approve_milestone)
from app.services.wallet_service import release_payment

router = APIRouter(prefix="/milestones", tags=["Milestones"])


# developer routes
@router.post("/{milestone_id}/start")
async def start_work(milestone_id: str):
    return await start_milestone(milestone_id)

@router.post("/{milestone_id}/submit")
async def submit_work(milestone_id: str):
    return await submit_milestone(milestone_id)

# Student route
@router.post("/{milestone_id}/approve")
async def approve_work(milestone_id: str):
    return await approve_milestone(milestone_id)

# Admin routes
@router.post("/{milestone_id}/release")
async def release_payment_api(milestone_id: str):
    return await release_payment(milestone_id)