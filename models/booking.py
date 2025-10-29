from sqlalchemy import Column, Integer, ForeignKey, DateTime, Float, String, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from db import Base


class BookingStatus(str, enum.Enum):
    pending = "pending"
    confirmed = "confirmed"
    cancelled = "cancelled"
    completed = "completed"

class Booking(Base):
    __tablename__ = "booking"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    room_id = Column(Integer, ForeignKey("room.id"), nullable=False)
    desk_id = Column(Integer, ForeignKey("desk.id"), nullable=False)
    start_date = Column(DateTime, nullable=False)
    and_date = Column(DateTime, nullable=False)
    total_price = Column(Float, nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.pending)
    notes = Column(String(255), nullable=False)
    created_at = Column(DateTime, nullable=False)

    user = relationship("User", backref="bookings")
    room = relationship("Room", backref="bookings")
    desk = relationship("Desk", backref="bookings")
    payment = relationship("Payment", backref="bookings")
    feedbacks = relationship("Feedback", back_populates="booking", cascade="all, delete-orphan")

    def __repr__(self):
        return f"Booking id={self.id} user_id={self.user_id} room_id={self.room_id}"