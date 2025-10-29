from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import TYPE_CHECKING

from db import Base

if TYPE_CHECKING:
    from .booking import Booking  # noqa: F401
    from .payment import Payment  # noqa: F401
    from .feedback import Feedback  # noqa: F401
    from .role import Role  # noqa: F401

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), index=True)
    email = Column(String(length=255), unique=True, index=True, nullable=False)
    phone = Column(String(length=255), unique=True, index=True, nullable=False)
    password = Column(String(length=255), nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"))
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)

    role = relationship("Role", back_populates="users")
    bookings = relationship("Booking", back_populates="user")
    payments = relationship("Payment", back_populates="user")
    feedbacks = relationship("Feedback", back_populates="user")
    invoices = relationship("Invoice", back_populates="user", cascade="all, delete-orphan")
    notifications = relationship("Notification", back_populates="user", cascade="all, delete-orphan")