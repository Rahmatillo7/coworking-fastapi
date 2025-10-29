from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Depends
from models.booking import Booking
from models.user import User
from schema.booking import BookingCreate, BookingResponse
from fastapi.security import OAuth2PasswordBearer
from core.security import SECRET_KEY, ALGORITHM
from jose import jwt, JWTError
from typing import List
from db import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials"
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("user_id")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise credentials_exception
    return user

def create_booking(booking: BookingCreate, db: Session, current_user: User) -> Booking:
    new_booking = Booking(
        user_id=current_user.id,
        room_id=booking.room_id,
        desk_id=booking.desk_id,
        start_time=booking.start_time,
        end_time=booking.end_time
    )
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return new_booking

def get_bookings(db: Session, current_user: User) -> List[Booking]:
    return db.query(Booking).filter(Booking.user_id == current_user.id).all()

def get_booking_by_id(booking_id: int, db: Session, current_user: User) -> Booking:
    booking = db.query(Booking).filter(Booking.id == booking_id, Booking.user_id == current_user.id).first()
    if not booking:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found")
    return booking

def update_booking_put(booking_id: int, form: BookingResponse, db: Session, current_user: User):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="There is no booking with this ID.")

    if current_user.role == 'admin' or booking.user_id == current_user.id:
        db.query(Booking).filter(Booking.id == booking_id).update({
            Booking.room_id: form.room_id,
            Booking.desk_id: form.desk_id,
            Booking.start_time: form.start_time,
            Booking.end_time: form.end_time
        })
        db.commit()
        return {"message": "Booking updated!"}
    else:
        raise HTTPException(status_code=403, detail="You do not have permission to update this booking.")

def delete_booking(booking_id: int, db: Session, current_user: User) -> dict:
    booking = get_booking_by_id(booking_id, db, current_user)
    db.delete(booking)
    db.commit()
    return {"detail": "Booking deleted successfully"}
