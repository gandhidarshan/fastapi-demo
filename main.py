from typing import List, Optional

from fastapi import FastAPI
from pydantic import BaseModel
import database

app = FastAPI()
database.create_table()

class UserCreate(BaseModel):
    name: str
    age: int

class User(BaseModel):
    id: int
    name: str
    age: int

# Success response model
class UserResponse(BaseModel):
    success: bool
    message: str
    user: Optional[User] = None

class AllUsersResponse(BaseModel):
    success: bool
    message: str
    users: List[User]

@app.post("/add",response_model=UserResponse)
def add(user: UserCreate):
    new_user = database.insert_user(user)
    return {
        "success": True,
        "message": "User created successfully",
        "user": new_user
    }

@app.get("/users/all",response_model=AllUsersResponse)
def get_all_users():
    users = database.get_all_user()
    return {
        "success": True,
        "message": "fetched all Users",
        "users": users
    }

@app.delete("/user/{id}",response_model=UserResponse)
def delete_user(id: int):
    is_deleted = database.delete_user(id)
    if not is_deleted:
        return {
            "success": False,
            "message": "User not found",
            "user": None
        }
    return {
        "success": True,
        "message": "User deleted successfully",
        "user": None
    }
