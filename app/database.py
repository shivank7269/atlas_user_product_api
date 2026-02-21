from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")

client = MongoClient(MONGO_URL)

db = client["atlas_db"]
user_collection = db["users"]  # we are making users and products
products_collection = db["products"]