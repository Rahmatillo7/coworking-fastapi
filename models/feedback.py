from sqlalchemy import Column, Integer, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from db import Base

class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    book_id = Column(Integer, ForeignKey("book.id"), nullable=False)
    rating = Column(Integer, nullable=False)
    comment = Column(Text, nullable=False)
    created = Column(DateTime, nullable=False)

    user = relationship("User", backref="feedback", foreign_keys=[user_id])
    book = relationship("Book", backref="feedback", foreign_keys=[book_id])

    def __repr__(self):
        return f"Invoice id={self.id} type={self.type} title={self.title}"