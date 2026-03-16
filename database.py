from motor.motor_asyncio import AsyncIOMotorClient
MONGO_URL = "mongodb://localhost:27017"
client = AsyncIOMotorClient(MONGO_URL)
database = client["social_db"]
user_collection = database["users"]