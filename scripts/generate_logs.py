import json
import os
import random
import uuid
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

# Configuration
TOTAL_USERS = 1000
TOTAL_TRANSACTIONS = 5000
OUTPUT_FILE = os.path.join("scripts", "raw_transaction_logs.json")

print("Initializing Enterprise Transaction Simulator...")

# Step 1: Pre-generate a pool of reliable users to maintain structural integrity
user_pool = []
for _ in range(TOTAL_USERS):
    user_pool.append({
        "user_id": str(uuid.uuid4())[:8],
        "primary_country": random.choice(["IN", "US", "GB", "CA", "SG"]),
        "base_currency": "INR"
    })

transactions = []
base_time = datetime.utcnow()

# Step 2: Populate regular standard transactions
for i in range(TOTAL_TRANSACTIONS):
    user = random.choice(user_pool)
    timestamp = base_time + timedelta(seconds=i * random.randint(1, 30))
    
    tx = {
        "transaction_id": str(uuid.uuid4()),
        "user_id": user["user_id"],
        "timestamp": timestamp.isoformat() + "Z",
        "amount": round(random.uniform(10.0, 5000.0), 2),
        "currency": user["base_currency"],
        "merchant_category": random.choice(["retail", "food", "entertainment", "travel", "utilities"]),
        "location": user["primary_country"],
        "device_type": random.choice(["ios", "android", "web"]),
        "ip_address": fake.ipv4()
    }
    transactions.append(tx)

print(f"Generated {TOTAL_TRANSACTIONS} base transactions.")

# Step 3: Inject Specific High-Risk Fraud Patterns intentionally
print("Injecting complex malicious fraud vectors...")

# Pattern A: Velocity Attack Scenario (User ID rapidly hammering the server)
fraud_user_1 = random.choice(user_pool)["user_id"]
attack_time = base_time + timedelta(hours=2)
for _ in range(8):
    attack_time += timedelta(seconds=2) # 2 seconds apart!
    transactions.append({
        "transaction_id": str(uuid.uuid4()),
        "user_id": fraud_user_1,
        "timestamp": attack_time.isoformat() + "Z",
        "amount": round(random.uniform(8000.0, 15000.0), 2), # High amounts
        "currency": "INR",
        "merchant_category": "electronics",
        "location": "IN",
        "device_type": "web",
        "ip_address": "192.168.1.105"
    })

# Pattern B: Geographically Impossible Scenario (Speed of Light violation)
fraud_user_2 = random.choice(user_pool)
geo_time = base_time + timedelta(hours=5)

# Transaction 1: Bengaluru, India
transactions.append({
    "transaction_id": str(uuid.uuid4()),
    "user_id": fraud_user_2["user_id"],
    "timestamp": geo_time.isoformat() + "Z",
    "amount": 150.00,
    "currency": "INR",
    "merchant_category": "food",
    "location": "IN",
    "device_type": "ios",
    "ip_address": "103.241.12.4"
})

# Transaction 2: Miami, USA (Only 3 minutes later!)
transactions.append({
    "transaction_id": str(uuid.uuid4()),
    "user_id": fraud_user_2["user_id"],
    "timestamp": (geo_time + timedelta(minutes=3)).isoformat() + "Z",
    "amount": 4999.99,
    "currency": "INR",
    "merchant_category": "luxury_goods",
    "location": "US",
    "device_type": "web",
    "ip_address": "172.56.21.89"
})

# Sort all records chronological order to resemble real streaming production ingest logs
transactions.sort(key=lambda x: x["timestamp"])

# Write out records cleanly as a standard line-delimited JSON or clean JSON array
with open(OUTPUT_FILE, "w") as f:
    json.dump(transactions, f, indent=4)

print(f"Success! Data serialized and saved completely to {OUTPUT_FILE}")