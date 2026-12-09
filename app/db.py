
import os
from datetime import datetime, timezone
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")

client = MongoClient(
    MONGODB_URL,
    serverSelectionTimeoutMS=5000
)

database = client["car_detection_db"]
collection = database["detection_history"]


def save_scan(scan_data):
    """saving the data for scaned image"""
    document = {
        **scan_data,
        "created_at": datetime.now(timezone.utc)
    }
    collection.insert_one(document)


def get_history(limit=10):
    """Retrieve the latest detection scans, newest first."""
    records = collection.find().sort(
        "created_at", -1
    ).limit(limit)

    history = []

    for record in records:
        record["_id"] = str(record["_id"])
        history.append(record)

    return history
