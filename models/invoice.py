from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from db import Base

class InvoiceStatus(str, enum.Enum):
    draft = "draft"        # Yaratilgan, lekin hali yuborilmagan
    sent = "sent"          # Foydalanuvchiga yuborilgan
    paid = "paid"          # To‘langan
    cancelled = "cancelled"

class Invoice(Base):
    __tablename__ = "invoice"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    booking_id = Column(Integer, ForeignKey("booking.id"), nullable=False)
    payment_id = Column(Integer, ForeignKey("payment.id"), nullable=False)

    invoice_number = Column(String(length=50), unique=True, nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(Enum(InvoiceStatus), nullable=False)
    issue_date = Column(DateTime, nullable=False)
    due_date = Column(DateTime, nullable=False)
    notes = Column(String, nullable=False)

    user = relationship("User", backref="invoices")
    payment = relationship("Payment", backref="invoices")
    booking = relationship("Booking", backref="invoices")


    def __repr__(self):
        return f"Invoice id={self.id} type={self.type} price={self.price}"