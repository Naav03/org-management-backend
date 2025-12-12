from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

client = AsyncIOMotorClient(settings.mongo_uri)
master_db = client[settings.master_db]

def get_master_db():
    return master_db

def get_org_collection_name(org_name: str) -> str:
    safe = "".join(c if c.isalnum() or c == "_" else "_" for c in org_name.lower().replace(" ", "_"))
    return f"org_{safe}"
