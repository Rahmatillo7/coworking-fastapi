from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db import Base

class Space(Base):
    __tablename__ = "space"
    id = Column(Integer, primary_key=True , index=True)
    name = Column(String(100), nullable=False)
    address = Column(String(100), nullable=False)
    city = Column(String(100), nullable=False)
    description = Column(String(1000), nullable=False)
    user_id = Column(Integer, ForeignKey("user.id"))
    creation_date = Column(String(100), nullable=False)


    rooms = relationship("Room", back_populates="space")
    feedbacks = relationship("Feedback", back_populates="space")
    users = relationship("User", back_populates="space")
    facilities = relationship("Facility", back_populates="space")


    def __repr__(self):
        return f"<Space({self.name}) name={self.name}  city={self.city}>"