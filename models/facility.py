from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from db import Base

class Facility(Base):
    __tablename__ = "facilities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)        # Facility nomi
    description = Column(Text, nullable=True)        # Facility haqida ma'lumot
    space_id = Column(Integer, ForeignKey("spaces.id"))  # Qaysi spacega tegishli

    space = relationship("Space", back_populates="facilities")
