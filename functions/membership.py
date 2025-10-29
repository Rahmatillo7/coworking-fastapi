from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.membership import Membership
from models.user import User
from schema.membership import MembershipCreate, MembershipUpdate, MembershipResponse
from datetime import datetime, timedelta

def create_membership(db: Session, membership_data: MembershipCreate, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Faqat admin qo‘sha oladi ")

    new_membership = Membership(
        name=membership_data.name,
        price=membership_data.price,
        duration_days=membership_data.duration_days,
        description=membership_data.description
    )
    db.add(new_membership)
    db.commit()
    db.refresh(new_membership)
    return new_membership


def get_all_memberships(db: Session):
    return db.query(Membership).all()


def get_membership_by_id(db: Session, membership_id: int):
    membership = db.query(Membership).filter(Membership.id == membership_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Membership topilmadi ")
    return membership


def update_membership(db: Session, membership_id: int, membership_data: MembershipUpdate, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Faqat admin yangilay oladi ")

    membership = db.query(Membership).filter(Membership.id == membership_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Membership topilmadi ")

    if membership_data.name is not None:
        membership.name = membership_data.name
    if membership_data.price is not None:
        membership.price = membership_data.price
    if membership_data.duration_days is not None:
        membership.duration_days = membership_data.duration_days
    if membership_data.description is not None:
        membership.description = membership_data.description

    db.commit()
    db.refresh(membership)
    return membership


def delete_membership(db: Session, membership_id: int, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Faqat admin o‘chira oladi ")

    membership = db.query(Membership).filter(Membership.id == membership_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Membership topilmadi ")

    db.delete(membership)
    db.commit()
    return {"message": "Membership muvaffaqiyatli o‘chirildi ✅"}
