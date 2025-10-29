from typing import Optional

from pydantic import BaseModel
from datetime import datetime

class InvoiceCreate(BaseModel):
    user_id: int
    booking_id: int
    amount: float
    status: str = "unpaid"

class InvoiceUpdate(BaseModel):
    amount: Optional[float]
    status: Optional[str]
    due_date: Optional[datetime]

class InvoiceResponse(BaseModel):
    id: int
    user_id: int
    booking_id: int
    amount: float
    status: str
    created_at: datetime

    class Config:
        orm_mode = True
