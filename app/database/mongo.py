import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv


load_dotenv()     #loading the env variables
mongo_uri=os.getenv("MONGO_URI")
client=AsyncIOMotorClient(mongo_uri)    #creating the mongo client
database=client["inventory_db"]     #using single database for project
async def get_db_client():      #helping to access mongo client for transactions
    return client
