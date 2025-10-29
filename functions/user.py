from fastapi import HTTPException, Depends, status
from sqlalchemy.orm import Session
from db import get_db
from models.user import User
from schema.user import UserCreate, UserLogin, UserResponse, UserUpdate
from core.security import get_password_hash, verify_password, create_access_token
from typing import List


def create_user(user: UserCreate, db: Session = Depends(get_db)) -> User:
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = get_password_hash(user.password)
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def get_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[User]:
    return db.query(User).offset(skip).limit(limit).all()


def get_user(user_id: int, db: Session = Depends(get_db)) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)) -> User:
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.full_name is not None:
        db_user.full_name = user.full_name
    if user.email is not None:
        db_user.email = user.email
    if user.password is not None:
        db_user.password = get_password_hash(user.password)
    if user.is_active is not None:
        db_user.is_active = user.is_active
    if user.is_admin is not None:
        db_user.is_admin = user.is_admin
    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(user_id: int, db: Session = Depends(get_db)) -> dict:
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)
    db.commit()
    return {"detail": "User deleted successfully"}


def login(user: UserLogin, db: Session = Depends(get_db)) -> dict:
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token({"user_id": db_user.id, "email": db_user.email})
    return {"access_token": token, "token_type": "bearer"}
