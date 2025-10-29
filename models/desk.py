from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from db import Base

class Desk(Base):
    __tablename__ = "desk"
    id = Column(Integer, primary_key=True, autoincrement=True)
    room_id = Column(Integer, ForeignKey("room.id"), nullable=False)
    numer = Column(Integer, nullable=False)
    is_active = Column(Boolean, nullable=False)

    room = relationship("Room", back_populates="desks")
    bookings = relationship("Book", back_populates="desk")

    def __repr__(self):
        return f"Desk id={self.id} num={self.numer} room={self.room} is_active={self.is_active}"