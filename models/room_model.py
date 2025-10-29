from sqlalchemy import Column, Integer, String, ForeignKey, Float, Enum
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
from db import Base

class RoomType(PyEnum):
    MEETING = "meeting"
    PRIVATE = "private"
    OPEN_SPACE = "open_space"

class Room(Base):
    __tablename__ = "room"

    id = Column(Integer, primary_key=True, autoincrement=True)
    space_id = Column(Integer, ForeignKey("space.id"), nullable=False)
    name = Column(String(100), nullable=False)
    room_type = Column(Enum(RoomType), nullable=False)
    price_per_hour = Column(Float, nullable=False)
    description = Column(String(1000), nullable=False)

    space = relationship("Space", back_populates="rooms")
    desks = relationship("Desk", back_populates="room")
    bookings = relationship("Booking", back_populates="room")

    def __repr__(self):
        return f"<Room({self.name}) type={self.room_type}>"
