from bson import ObjectId
from datetime import datetime
from app.config.database import ( milestones_collection, payments_collection, wallet_collection, wallet_transactions_collection)


async def release_payment(milestone_id):

    milestone = await milestones_collection.find_one(
        {"_id": ObjectId(milestone_id)}
    )

    if milestone["status"] != "approved":
        return {"error": "Milestone not approved"}

    payment = await payments_collection.find_one(
        {"milestone_id": milestone_id}
    )

    amount = payment["amount"]

    professional_id = milestone["professional_id"]

    await wallet_collection.update_one(
        {"user_id": professional_id},
        {"$inc": {"balance": amount}}
    )

    await wallet_transactions_collection.insert_one({
        "user_id": professional_id,
        "amount": amount,
        "type": "credit",
        "source": "milestone_release",
        "reference_id": milestone_id,
        "created_at": datetime.utcnow()
    })

    await milestones_collection.update_one(
        {"_id": ObjectId(milestone_id)},
        {"$set": {"status": "released"}}
    )
    return {"message": "Payment credited to professional wallet"}

async def get_wallet(user_id):
    wallet = await wallet_collection.find_one(
        {"user_id": user_id}
    )
    return wallet


async def request_withdraw(user_id, amount):

    wallet = await wallet_collection.find_one(
        {"user_id": user_id}
    )
    if wallet["balance"] < amount:
        return {"error": "Insufficient balance"}

    await wallet_collection.update_one(
        {"user_id": user_id},
        {"$inc": {"balance": -amount}}
    )
    await wallet_transactions_collection.insert_one({
        "user_id": user_id,
        "amount": amount,
        "type": "withdrawal_request",
        "status": "pending"
    })

    return {"message": "Withdrawal request sent to admin"}