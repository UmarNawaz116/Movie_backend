import os
from dotenv import load_dotenv
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

# Load environment variables from .env
load_dotenv()

# Get MongoDB connection details from environment variables
MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://umar_nawaz:qaz123wsx@cluster0.qidbrfr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
DB_NAME = os.getenv("DB_NAME", "sample_mflix")

class Database:
    client: Optional[AsyncIOMotorClient] = None
    db: Optional[AsyncIOMotorDatabase] = None

db_client = Database()

async def connect_to_mongo():
    """Connect to MongoDB Atlas cluster."""
    # ensure DB_NAME is a string without surrounding quotes
    db_name = (DB_NAME or "sample_mflix").strip('"').strip("'")
    uri = MONGO_URI or "mongodb+srv://umar_nawaz:qaz123wsx@cluster0.qidbrfr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

    print(f"Connecting to MongoDB at {uri} (database: {db_name})...")
    db_client.client = AsyncIOMotorClient(uri)
    db_client.db = db_client.client[db_name]
    try:
        await db_client.client.admin.command("ping")
        print(f"Successfully connected to MongoDB! Database: {db_name}")
        # List collections to verify
        collections = await db_client.db.list_collection_names()
        print(f"Available collections: {', '.join(collections)}")
    except Exception as e:
        print(f"Failed to connect to MongoDB: {e}")

async def close_mongo_connection():
    """Closes the MongoDB connection."""
    if db_client.client:
        db_client.client.close()
        db_client.client = None
        db_client.db = None

def get_database() -> AsyncIOMotorDatabase:
    if db_client.db is None:
        raise Exception("Database not initialized. Call connect_to_mongo first.")
    return db_client.db