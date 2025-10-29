from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.roles import Role
from models.user import User
from schema.user import UserCreate, UserUpdate
from core.security import hash_password, verify_password, create_access_token


def create_user(user_data: UserCreate, db: Session):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email allaqachon ro‘yxatdan o‘tgan ")

    role = db.query(Role).filter(Role.name == "user").first()
    if not role:
        raise HTTPException(status_code=400, detail="Role 'user' topilmadi, aval roles jadvalni toldiring ")

    new_user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        phone=user_data.phone,
        password=hash_password(user_data.password),
        role_id=role.id,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login_user(email: str, password: str, db: Session):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Login yoki parol noto‘g‘ri ")

    access_token = create_access_token({"user_id": user.id, "role": user.role.name})
    return {"access_token": access_token, "token_type": "bearer"}


def get_all_users(db: Session, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Siz admin emassiz ")
    return db.query(User).all()


def update_user_role(user_id: int, new_role_name: str, db: Session, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Faqat admin rolni o‘zgartira oladi ")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi ❌")

    new_role = db.query(Role).filter(Role.name == new_role_name).first()
    if not new_role:
        raise HTTPException(status_code=404, detail=f"Role '{new_role_name}' topilmadi ")

    user.role_id = new_role.id
    db.commit()
    db.refresh(user)
    return {"message": f"{user.full_name} roli {new_role_name} ga o‘zgartirildi "}


def delete_user(user_id: int, db: Session, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Faqat admin foydalanuvchini o‘chira oladi ")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi ")

    db.delete(user)
    db.commit()
    return {"message": f"{user.full_name} tizimdan muvaffaqiyatli o‘chirildi "}
