from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime, timedelta
import enum
from db import Base

class MembershipType(enum.Enum):
    basic = "Basic"
    premium = "Premium"
    unlimited = "Unlimited"

class Membership(Base):
    __tablename__ = "membership"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    type = Column(Enum(MembershipType), default=MembershipType.basic)
    price = Column(Float, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    is_active = Column(Boolean, nullable=False)

    user = relationship("User", back_populates="memberships")

    def __repr__(self):
        return f"Membership id={self.id} type={self.type} price={self.price}"
