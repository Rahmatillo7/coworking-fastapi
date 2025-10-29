from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class NotificationCreate(BaseModel):
    user_id: int
    title: str
    message: str
    type: str = "info"


class NotificationUpdate(BaseModel):
    title: Optional[str]
    message: Optional[str]
    type: Optional[str]
    is_read: Optional[bool]


class NotificationResponse(BaseModel):
    id: int
    user_id: int
    title: str
    message: str
    type: str
    is_read: bool
    created_at: datetime

    class Config:
        orm_mode = True
