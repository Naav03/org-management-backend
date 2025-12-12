from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from jose import jwt, JWTError
from .config import settings
from .database import get_master_db
from bson import ObjectId

security = HTTPBearer()

def decode_token(token: str):
    try:
        return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
    except JWTError:
        raise HTTPException(401, "Invalid token")

async def get_current_admin(credentials=Depends(security)):
    token = credentials.credentials
    payload = decode_token(token)
    admin_id = payload.get("admin_id")
    if not admin_id:
        raise HTTPException(401, "Invalid token payload")

    db = get_master_db()
    admin = await db["admins"].find_one({"_id": ObjectId(admin_id)})
    if not admin:
        raise HTTPException(401, "Admin not found")
    return payload
