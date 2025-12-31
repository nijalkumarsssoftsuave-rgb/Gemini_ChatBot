from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")

db = client["chatbot_db"]
collection = db["chats"]

def save_chat(user_id, role, content):
    collection.insert_one({
        "user_id": user_id,
        "role": role,
        "content": content,
        "timestamp": datetime.utcnow()
    })

def get_last_5_pairs(user_id):
    chats = list(
        collection.find({"user_id": user_id})
        .sort("timestamp", -1)
        .limit(10)
    )
    return chats[::-1] 
