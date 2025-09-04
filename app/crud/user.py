from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import get_password_hash, verify_password
from app.config import db

def create_user(user_data: UserCreate):
    user = User(db)
    hashed_password = get_password_hash(user_data.password)
    user_dict = user_data.dict()
    user_dict["password"] = hashed_password
    result = user.create_user(user_dict)
    return result.inserted_id

def authenticate_user(username: str, password: str):
    user = User(db)
    user_obj = user.find_by_username(username)
    if not user_obj:
        return None
    
    if not verify_password(password, user_obj["password"]):
        return None
    
    return user_obj