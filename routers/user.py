from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from db import get_db
from functions.booking import get_current_user
from models.user import User
from schema.user import UserCreate, UserUpdate, UserResponse
from functions.user import get_user, get_users, create_user,delete_user,update_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/users/create", response_model=UserResponse)
def create_new_user(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(user, db)


@router.get("/users/view", response_model=List[UserResponse])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_users(skip, limit, db)


@router.get("/users/view/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    return get_user(user_id, db)


@router.put("/users/update/{user_id}", response_model=UserResponse)
def update_existing_user(
    user_id: int,
    user: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_admin and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="You cannot update this user.")
    return update_user(user_id, user, db)


@router.delete("/users/delete/{user_id}", response_model=dict)
def delete_existing_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_admin and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="You cannot delete this user.")
    return delete_user(user_id, db)
