from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models.payments import Payment
from schema.payment import PaymentCreate, PaymentUpdate
from models.user import User


def create_payment(payment_data: PaymentCreate, db: Session, current_user: User):
    new_payment = Payment(
        amount=payment_data.amount,
        method=payment_data.method,
        status=payment_data.status,
        user_id=current_user.id
    )
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)
    return {"message": "Payment created successfully", "payment": new_payment}


def get_all_payments(db: Session, current_user: User):
    if current_user.role and current_user.role.name == "admin":
        payments = db.query(Payment).all()
    else:
        payments = db.query(Payment).filter(Payment.user_id == current_user.id).all()

    return {"total": len(payments), "payments": payments}


def get_payment_by_id(payment_id: int, db: Session, current_user: User):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()

    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )

    if current_user.role.name != "admin" and payment.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this payment"
        )

    return payment


def update_payment(payment_id: int, payment_data: PaymentUpdate, db: Session, current_user: User):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")

    if current_user.role.name != "admin" and payment.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    payment.amount = payment_data.amount or payment.amount
    payment.method = payment_data.method or payment.method
    payment.status = payment_data.status or payment.status

    db.commit()
    db.refresh(payment)

    return {"message": "Payment updated successfully", "payment": payment}


def delete_payment(payment_id: int, db: Session, current_user: User):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")

    if current_user.role.name != "admin" and payment.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    db.delete(payment)
    db.commit()

    return {"message": "Payment deleted successfully"}
