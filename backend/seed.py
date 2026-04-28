from pymongo import MongoClient
from faker import Faker
import random
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os

load_dotenv()

fake = Faker()
client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]

def seed_users():
    db.users.drop()
    users = []
    plans = ['Free', 'Pro', 'Enterprise']
    statuses = ['active', 'inactive']
    for _ in range(50):
        users.append({
            "name": fake.name(),
            "email": fake.email(),
            "plan": random.choice(plans),
            "status": random.choices(statuses, weights=[80, 20])[0],
            "joined": (datetime.now() - timedelta(days=random.randint(1, 365))).strftime("%Y-%m-%d"),
            "revenue": round(random.uniform(0, 5000), 2)
        })
    db.users.insert_many(users)
    print(f"✅ Seeded {len(users)} users")

def seed_revenue():
    db.revenue.drop()
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue_data = []
    for month in months:
        rev = random.randint(20000, 80000)
        exp = random.randint(10000, 40000)
        revenue_data.append({
            "month": month,
            "revenue": rev,
            "expenses": exp,
            "profit": rev - exp
        })
    db.revenue.insert_many(revenue_data)
    print(f"✅ Seeded revenue data")

def seed_user_growth():
    db.user_growth.drop()
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    growth_data = []
    total = 500
    for month in months:
        total += random.randint(50, 300)
        active = int(total * random.uniform(0.6, 0.85))
        growth_data.append({
            "month": month,
            "users": total,
            "active": active
        })
    db.user_growth.insert_many(growth_data)
    print(f"✅ Seeded user growth data")

def seed_traffic():
    db.traffic.drop()
    sources = [
        {"name": "Organic", "value": random.randint(30, 50)},
        {"name": "Social", "value": random.randint(15, 25)},
        {"name": "Direct", "value": random.randint(10, 20)},
        {"name": "Referral", "value": random.randint(5, 15)},
        {"name": "Email", "value": random.randint(5, 10)},
    ]
    db.traffic.insert_many(sources)
    print(f"✅ Seeded traffic data")

def seed_activity():
    db.activity.drop()
    actions = [
        ("signed up", "signup"),
        ("purchased Pro plan", "purchase"),
        ("upgraded to Enterprise", "upgrade"),
        ("cancelled subscription", "cancel"),
        ("purchased add-on", "purchase"),
    ]
    activities = []
    for _ in range(20):
        action, atype = random.choice(actions)
        minutes_ago = random.randint(1, 1440)
        if minutes_ago < 60:
            time_str = f"{minutes_ago}m ago"
        elif minutes_ago < 1440:
            time_str = f"{minutes_ago // 60}h ago"
        else:
            time_str = "1d ago"
        activities.append({
            "user": fake.name(),
            "action": action,
            "type": atype,
            "time": time_str
        })
    db.activity.insert_many(activities)
    print(f"✅ Seeded activity data")

if __name__ == "__main__":
    seed_users()
    seed_revenue()
    seed_user_growth()
    seed_traffic()
    seed_activity()
    print("🎉 Database seeded successfully!")