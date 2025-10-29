from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.auth import get_current_user
from db import get_db
from functions.invoice import (
    create_invoice,
    get_all_invoices,
    update_invoice,
    delete_invoice, get_user_invoices
)
from models.user import User
from schema.invoice import InvoiceCreate, InvoiceUpdate

invoices_router = APIRouter(prefix="/invoices", tags=["Invoices"])


@invoices_router.post("/invoices/create")
def create_new_invoice(invoice_data: InvoiceCreate,db: Session = Depends(get_db),
                current_user: User = Depends(get_current_user)):
    return create_invoice(invoice_data, db, current_user)


@invoices_router.get("/invoices/view")
def get_invoices(db: Session = Depends(get_db),
                 current_user: User = Depends(get_current_user)):
    return get_all_invoices(db, current_user)


@invoices_router.get("/invoices/view/{invoice_id}")
def get_invoice(invoice_id: int,db: Session = Depends(get_db),
                    current_user: User = Depends(get_current_user)):
    return get_user_invoices(invoice_id, db, current_user)


@invoices_router.put("/invoices/update/{invoice_id}")
def update_invoice_data(invoice_id: int,invoice_data: InvoiceUpdate,db: Session = Depends(get_db),
                    current_user: User = Depends(get_current_user)):
    return update_invoice(invoice_id, invoice_data, db, current_user)


@invoices_router.delete("/invoices/delete/{invoice_id}")
def delete_invoice_data(invoice_id: int,db: Session = Depends(get_db),
                    current_user: User = Depends(get_current_user)):
    return delete_invoice(invoice_id, db, current_user)
