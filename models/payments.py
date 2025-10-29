from sqlalchemy import Column, Integer, ForeignKey, Float, DateTime, String, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from db import Base


class PaymentStatus(str, enum.Enum):
    pending = "pending"
    paid = "paid"
    failed = "failed"
    refunded = "refunded"

class PaymentMethod(str, enum.Enum):
    cash = "cash"
    card = "card"
    online = "online"

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, nullable=False)
    amount = Column(Float, nullable=False)
    booking_id = Column(Integer, ForeignKey("bookings.id"),nullable=False)
    method = Column(Enum(PaymentMethod), nullable=False)
    status = Column(Enum(PaymentStatus), nullable=False)
    transaction_id = Column(Integer, ForeignKey("transactions.id"),nullable=False)
    created_at = Column(DateTime, nullable=False)

    booking = relationship("Booking", backref="payments")

    def __repr__(self):
        return f"Payment id={self.id} amount={self.amount} status={self.status}"