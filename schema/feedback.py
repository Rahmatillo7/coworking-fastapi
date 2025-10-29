from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class FeedbackCreate(BaseModel):
    user_id: int
    booking_id: int
    rating: int
    comment: Optional[str]

class FeedbackUpdate(BaseModel):
    rating: Optional[int] = None
    comment: Optional[str] = None


class FeedbackResponse(BaseModel):
    id: int
    user_id: int
    booking_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True
