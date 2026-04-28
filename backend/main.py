from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="SaaS Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = AsyncIOMotorClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]

@app.get("/api/stats")
async def get_stats():
    users = await db.users.count_documents({})
    active = await db.users.count_documents({"status": "active"})
    pipeline = [{"$group": {"_id": None, "total": {"$sum": "$revenue"}, "orders": {"$sum": 1}}}]
    result = await db.users.aggregate(pipeline).to_list(1)
    total_revenue = result[0]["total"] if result else 0
    total_orders = result[0]["orders"] if result else 0
    return {
        "total_revenue": round(total_revenue, 2),
        "total_users": users,
        "active_users": active,
        "total_orders": total_orders,
        "revenue_growth": 12.5,
        "user_growth": 8.3,
        "order_growth": 5.7
    }

@app.get("/api/revenue")
async def get_revenue():
    data = await db.revenue.find({}, {"_id": 0}).to_list(12)
    return data

@app.get("/api/user-growth")
async def get_user_growth():
    data = await db.user_growth.find({}, {"_id": 0}).to_list(12)
    return data

@app.get("/api/traffic")
async def get_traffic():
    data = await db.traffic.find({}, {"_id": 0}).to_list(10)
    return data

@app.get("/api/users")
async def get_users():
    users = await db.users.find({}, {"_id": 0}).to_list(20)
    for i, user in enumerate(users):
        user["id"] = str(i)
    return users

@app.get("/api/activity")
async def get_activity():
    data = await db.activity.find({}, {"_id": 0}).to_list(15)
    for i, item in enumerate(data):
        item["id"] = str(i)
    return data

@app.get("/")
def root():
    return {"message": "SaaS Dashboard API running!"}