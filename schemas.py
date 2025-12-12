from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class OrgCreateRequest(BaseModel):
    organization_name: str
    email: EmailStr
    password: str

class OrgResponse(BaseModel):
    organization_name: str
    collection_name: str
    admin_email: EmailStr
    org_id: str

class OrgUpdateRequest(BaseModel):
    organization_name: str
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    new_organization_name: Optional[str] = None

class OrgDeleteRequest(BaseModel):
    organization_name: str

class AdminLoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
