from .database import get_master_db, get_org_collection_name
from .utils import hash_password, verify_password
from bson.objectid import ObjectId
import datetime

MASTER_ORG_COLLECTION = "organizations"
MASTER_ADMIN_COLLECTION = "admins"

async def org_exists(name: str):
    db = get_master_db()
    return await db[MASTER_ORG_COLLECTION].find_one({"organization_name": name})

async def create_organization(name, email, password):
    db = get_master_db()
    if await org_exists(name):
        raise ValueError("Organization exists")

    hashed = hash_password(password)
    admin_res = await db[MASTER_ADMIN_COLLECTION].insert_one({"email": email.lower(), "password": hashed})
    admin_id = admin_res.inserted_id

    coll = get_org_collection_name(name)
    org_res = await db[MASTER_ORG_COLLECTION].insert_one({
        "organization_name": name,
        "collection_name": coll,
        "admin_user_id": admin_id,
        "created_at": datetime.datetime.utcnow()
    })
    await db.create_collection(coll)

    return {
        "org_id": str(org_res.inserted_id),
        "organization_name": name,
        "collection_name": coll,
        "admin_email": email.lower()
    }

async def get_organization(name):
    db = get_master_db()
    org = await db[MASTER_ORG_COLLECTION].find_one({"organization_name": name})
    if not org:
        return None
    org["org_id"] = str(org["_id"])
    org["admin_user_id"] = str(org["admin_user_id"])
    return org

async def login_admin(email, password):
    db = get_master_db()
    admin = await db[MASTER_ADMIN_COLLECTION].find_one({"email": email.lower()})
    if not admin or not verify_password(password, admin["password"]):
        return None
    org = await db[MASTER_ORG_COLLECTION].find_one({"admin_user_id": admin["_id"]})
    return {"admin_id": str(admin["_id"]), "org": org}

async def delete_organization(name, admin_id):
    db = get_master_db()
    org = await db[MASTER_ORG_COLLECTION].find_one({"organization_name": name})
    if not org:
        return False
    if str(org["admin_user_id"]) != admin_id:
        raise PermissionError("Not authorized")

    await db.drop_collection(org["collection_name"])
    await db[MASTER_ADMIN_COLLECTION].delete_one({"_id": org["admin_user_id"]})
    await db[MASTER_ORG_COLLECTION].delete_one({"_id": org["_id"]})
    return True
