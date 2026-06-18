from fastapi import APIRouter
from app.services.payment_service import create_milestone_payment, verify_payment

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/fund/{milestone_id}")
async def fund_milestone(milestone_id: str, student_id: str):
    return await create_milestone_payment(milestone_id, student_id)

@router.post("/payment/verify")
async def verify_payment_api(data: dict):
    result = await verify_payment( data["order_id"], data["payment_id"], data["signature"])
    return result