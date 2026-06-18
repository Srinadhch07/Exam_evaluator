from bson import ObjectId
from datetime import datetime
import logging
import os
from dotenv import load_dotenv

from app.config.database import milestones_collection, payments_collection
from app.utils.razorpay_client import client

load_dotenv()

logger = logging.getLogger(__name__)


ENV = os.getenv("ENV", "dev")

async def create_milestone_payment(milestone_id, student_id):

    milestone = await milestones_collection.find_one({"_id": ObjectId(milestone_id)})
    if not milestone:
        return {"error": "Milestone not found"}
    if milestone["status"] != "pending":
        return {"error": "Milestone cannot be funded"}
    amount = milestone["amount"]
    order = client.order.create({
        "amount": amount * 100,
        "currency": "INR",
        "payment_capture": 1
    })
    payment_doc = {
        "milestone_id": milestone_id,
        "student_id": student_id,
        "order_id": order["id"],
        "amount": amount,
        "status": "created",
        "created_at": datetime.utcnow()
    }
    await payments_collection.insert_one(payment_doc)
    return {
        "order_id": order["id"],
        "amount": amount,
        "currency": "INR"
    }

async def verify_payment(order_id, payment_id=None, signature=None):
    params = {
        "razorpay_order_id": order_id,
        "razorpay_payment_id": payment_id,
        "razorpay_signature": signature
    }
    try:

        if ENV.lower() != "dev":
            # Bypassing payment verification
            client.utility.verify_payment_signature(params)

        payment = await payments_collection.find_one({"order_id": order_id})
        await payments_collection.update_one(
            {"order_id": order_id},
            {"$set": {"status": "holding"}}
        )   
        await milestones_collection.update_one(
            {"_id": ObjectId(payment["milestone_id"])},
            {"$set": {"status": "funded"}}
        )
        return {"message": "Payment successful and escrow funded"}
    except:
        return {"error": "Payment verification failed"}
    