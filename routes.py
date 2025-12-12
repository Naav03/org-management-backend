from fastapi import APIRouter, HTTPException, Depends
from .schemas import *
from . import crud, utils
from .auth import get_current_admin
from .database import get_master_db
from bson import ObjectId

router = APIRouter()

@router.post("/org/create", response_model=OrgResponse)
async def create_org(payload: OrgCreateRequest):
    try:
        return await crud.create_organization(payload.organization_name, payload.email, payload.password)
    except ValueError as e:
        raise HTTPException(400, str(e))

@router.get("/org/get_by_name", response_model=OrgResponse)
async def get_org_by_name(organization_name: str):
    org = await crud.get_organization(organization_name)
    if not org:
        raise HTTPException(404, "Not found")

    db = get_master_db()
    admin = await db["admins"].find_one({"_id": ObjectId(org["admin_user_id"])})
    return {
        "organization_name": org["organization_name"],
        "collection_name": org["collection_name"],
        "admin_email": admin["email"],
        "org_id": org["org_id"]
    }

@router.post("/admin/login", response_model=TokenResponse)
async def admin_login(payload: AdminLoginRequest):
    login = await crud.login_admin(payload.email, payload.password)
    if not login:
        raise HTTPException(401, "Invalid credentials")

    token = utils.create_access_token({
        "admin_id": login["admin_id"],
        "org_name": login["org"]["organization_name"],
        "org_id": str(login["org"]["_id"])
    })
    return {"access_token": token}

@router.delete("/org/delete")
async def delete_org(payload: OrgDeleteRequest, current_admin=Depends(get_current_admin)):
    ok = await crud.delete_organization(payload.organization_name, current_admin["admin_id"])
    if not ok:
        raise HTTPException(404, "Not found")
    return {"detail": "deleted"}
