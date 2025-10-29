from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from schema.booking import BookingCreate, BookingResponse
from functions.booking import get_booking_by_id, create_booking, get_bookings, delete_booking, get_current_user, update_booking_put
from models.user import User

booking_router = APIRouter(prefix="/bookings", tags=["Bookings"])

@booking_router.post("/booking/create")
def create(booking: BookingCreate, db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):
    return create_booking(booking, db, current_user)

@booking_router.get("/booking/view/")
def read_all(db: Session = Depends(get_db),
             current_user: User = Depends(get_current_user)):
    return get_bookings(db, current_user)

@booking_router.get("/booking/view{booking_id}")
def read_one(booking_id: int, db: Session = Depends(get_db),
             current_user: User = Depends(get_current_user)):
    return get_booking_by_id(booking_id, db, current_user)

@booking_router.put("/booking/update{booking_id}")
def update_one(ident: int,form: BookingResponse, db: Session = Depends(get_db),
               current_user: User = Depends(get_current_user)):
    return update_booking_put(form,ident, db, current_user)

@booking_router.delete("/booking/delete/{booking_id}")
def delete(booking_id: int, db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):
    return delete_booking(booking_id, db, current_user)
