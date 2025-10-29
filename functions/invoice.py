from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.invoice import Invoice
from models.user import User
from models.payments import Payment
from schema.invoice import InvoiceCreate, InvoiceUpdate


def create_invoice(data: InvoiceCreate, db: Session, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Ruxsat yo‘q")

    payment = db.query(Payment).filter(Payment.id == data.payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment topilmadi")

    new_invoice = Invoice(
        user_id=data.user_id,
        amount=data.amount,
        status=data.status,
        due_date=data.due_date,
        payment_id=data.payment_id,
    )
    db.add(new_invoice)
    db.commit()
    db.refresh(new_invoice)
    return new_invoice


def get_all_invoices(db: Session, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Ruxsat yo‘q")

    return db.query(Invoice).all()


def get_user_invoices(db: Session, current_user: User):
    return db.query(Invoice).filter(Invoice.user_id == current_user.id).all()


def update_invoice(invoice_id: int, data: InvoiceUpdate, db: Session, current_user: User):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice topilmadi")

    if current_user.role.name != "admin" and invoice.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Ruxsat yo‘q")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(invoice, key, value)

    db.commit()
    db.refresh(invoice)
    return invoice


def delete_invoice(invoice_id: int, db: Session, current_user: User):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Ruxsat yo‘q")

    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice topilmadi")

    db.delete(invoice)
    db.commit()
    return {"message": "Invoice o‘chirildi"}
