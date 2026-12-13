from typing import List, Optional

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
users =[]

class User(BaseModel):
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
def add(user: User):
    users.append(user)
    return {
        "success": True,
        "message": "User created successfully",
        "user": user
    }

@app.get("/users/all",response_model=AllUsersResponse)
def get_all_users():
    return {
        "success": True,
        "message": "fetched all Users",
        "users": users
    }

@app.delete("/users/last_delete",response_model=UserResponse)
def delete_last_user():
    if not users:
        return {
            "success": False,
            "message": "No user to delete",
            "user": None
        }
    last_user = users[-1]
    users.remove(last_user)
    return {
        "success": True,
        "message": "User removed successfully",
        "user": last_user
    }
