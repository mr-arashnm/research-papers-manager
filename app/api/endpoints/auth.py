from fastapi import APIRouter, Depends, HTTPException, Header
from fastapi.security import OAuth2PasswordBearer
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.crud.user import create_user, authenticate_user
from app.core.security import create_access_token
from app.config import db, redis_client

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.post("/signup", response_model=dict, status_code=201)
def signup(user: UserCreate):
    """
    ثبت‌نام کاربر جدید
    - اعتبارسنجی ورودی‌ها توسط Pydantic
    - بررسی تکراری نبودن نام کاربری در Redis
    - هش کردن رمز عبور و ذخیره در MongoDB
    - ذخیره نام کاربری در Redis
    """
    try:
        # check if username already exists in Redis
        if redis_client.hexists("usernames", user.username):
            raise HTTPException(status_code=409, detail="Username already exists")
        
        # create user in database
        user_id = create_user(user)
        
        # store username in Redis for quick future lookup
        redis_client.hset("usernames", user.username, "1")
        
        return {
            "message": "User registered successfully",
            "user_id": str(user_id)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Registration failed: {str(e)}")

@router.post("/login", response_model=dict)
def login(user_credentials: UserLogin):
    """
    ورود کاربر
    - اعتبارسنجی ورودی‌ها توسط Pydantic
    - بررسی وجود کاربر و صحت رمز عبور
    - تولید توکن JWT
    """
    try:
        user = authenticate_user(user_credentials.username, user_credentials.password)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        
        access_token = create_access_token(data={"sub": user["username"]})
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Login failed: {str(e)}")