from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, DateTime, Enum
from sqlalchemy.orm import relationship
import enum
from db import Base


class NotificationType(str, enum.Enum):
    booking = "booking"
    payment = "payment"
    invoice = "invoice"
    system = "system"

class Notification(Base):
    __tablename__ = "notification"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"),nullable=False)
    type = Column(Enum(NotificationType), nullable=False)
    title = Column(String(100), nullable=False)
    message = Column(String(200), nullable=False)
    is_active = Column(Boolean, nullable=False)
    created_at = Column(DateTime, nullable=False)

    users = relationship("User", backref="notification")

    def __repr__(self):
        return f"Invoice id={self.id} type={self.type} title={self.title}"