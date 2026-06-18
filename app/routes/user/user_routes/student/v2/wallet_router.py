from fastapi import APIRouter
from app.services.wallet_service import ( get_wallet, request_withdraw)

router = APIRouter(prefix="/wallet", tags=["Wallet"])

@router.get("/{user_id}")
async def wallet_balance(user_id: str):
    return await get_wallet(user_id)


@router.post("/withdraw")
async def withdraw(user_id: str, amount: int):
    return await request_withdraw(user_id, amount)