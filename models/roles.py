from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship, sessionmaker

from db import Base


class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True)
    name = Column(String(length=100), unique=True, nullable=False)
    description = Column(String(length=255), nullable=False)

    users = relationship("User", back_populates="role")

    def __repr__(self):
        return f"<Role({self.name})> name={self.name}"