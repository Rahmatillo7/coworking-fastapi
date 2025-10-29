from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from core.auth import get_current_user
from db import get_db
from models.user import User
from schema.user import UserCreate
from functions.role import create_user,login_user,get_all_users,update_user_role,delete_user

role_router = APIRouter(prefix="/users", tags=["Users"])


@role_router.post("/register")
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    return create_user(user_data, db)


@role_router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return login_user(form_data.username, form_data.password, db)


@role_router.get("/role/view", response_model=list)
def get_users(db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return get_all_users(db, current_user)


@role_router.put("/role/update/{user_id}")
def change_role(user_id: int,new_role: str,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return update_user_role(user_id, new_role, db, current_user)


@role_router.delete("/role/delete/{user_id}")
def remove_user(user_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return delete_user(user_id, db, current_user)
