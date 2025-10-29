from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.auth import get_current_user
from db import get_db
from functions.payments import (create_payment,get_all_payments,get_payment_by_id,update_payment,delete_payment)
from models.user import User
from schema.payment import PaymentCreate, PaymentUpdate

payment_router = APIRouter(prefix="/payments", tags=["Payments"])


@payment_router.post("/")
def create_new_payment(payment_data: PaymentCreate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return create_payment(payment_data, db, current_user)


@payment_router.get("/")
def get_payments(db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return get_all_payments(db, current_user)


@payment_router.get("/{payment_id}")
def get_payment(payment_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return get_payment_by_id(payment_id, db, current_user)


@payment_router.put("/{payment_id}")
def update_payment_data(payment_id: int,payment_data: PaymentUpdate,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return update_payment(payment_id, payment_data, db, current_user)


@payment_router.delete("/{payment_id}")
def delete_payment_data(payment_id: int,db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    return delete_payment(payment_id, db, current_user)
