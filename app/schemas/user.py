# app/schemas/user.py
from pydantic import BaseModel, EmailStr, constr, field_validator

class UserCreate(BaseModel):
    username: constr(min_length=3, max_length=20, pattern=r'^[a-zA-Z0-9_]+$') # type: ignore
    name: constr(min_length=1, max_length=100) # type: ignore
    email: EmailStr
    password: constr(min_length=8) # type: ignore
    department: constr(min_length=1, max_length=100) # type: ignore

class UserLogin(BaseModel):
    username: constr(min_length=1) # type: ignore
    password: constr(min_length=1) # type: ignore

class UserResponse(BaseModel):
    id: str
    username: str
    name: str
    email: str
    department: str