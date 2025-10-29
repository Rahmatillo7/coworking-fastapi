from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class PaymentCreate(BaseModel):
    booking_id: int
    user_id: int
    amount: float
    status: str = "pending"

class PaymentUpdate(BaseModel):
    amount: Optional[float] = None
    method: Optional[str] = None
    status: Optional[str] = None

class PaymentResponse(BaseModel):
    id: int
    booking_id: int
    user_id: int
    amount: float
    status: str
    payment_date: datetime

    class Config:
        orm_mode = True
